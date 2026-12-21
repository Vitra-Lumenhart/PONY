"""Reconstruct Joel Baptista's MIT-licensed URDF and COLLADA visual assets.
Run: blender -b --disable-autoexec --python model/build_joel.py
No hardware, networking, or upstream code execution. Original DAE files untouched.
The model is an independent geometric hypothesis, NOT a verified PiDog V2 CAD.
"""
from pathlib import Path
import xml.etree.ElementTree as ET
import math, json, hashlib
import bpy
from mathutils import Matrix, Vector, Euler

ROOT = Path(__file__).resolve().parents[1]
UP = ROOT / 'third_party/joel_pidog_ros2/pidog_description'
OUT = ROOT / 'model'
NS = {'c':'http://www.collada.org/2005/11/COLLADASchema'}
I = Matrix.Identity(4)
bpy.ops.wm.read_factory_settings(use_empty=True)

def transform(origin):
    if origin is None: return I.copy()
    xyz=tuple(map(float,origin.get('xyz','0 0 0').split()))
    rpy=tuple(map(float,origin.get('rpy','0 0 0').split()))
    return Matrix.Translation(Vector(xyz)) @ Euler(rpy,'XYZ').to_matrix().to_4x4()

def dae_mesh(path):
    """Strict decoder for the specific Blender-exported COLLADA subset (meter, Z_UP, triangles).
    Honor position accessors, triangle input stride, and visual-scene node matrices.
    Fail on unsupported geometries/transforms, rather than silently approximating.
    """
    r=ET.parse(path).getroot()
    assert r.find('c:asset/c:unit',NS).get('meter')=='1'
    assert r.findtext('c:asset/c:up_axis',namespaces=NS)=='Z_UP'
    geometries={}
    for g in r.findall('c:library_geometries/c:geometry',NS):
        m=g.find('c:mesh',NS)
        assert m is not None
        sources={}
        for s in m.findall('c:source',NS):
            a=s.find('c:float_array',NS); ac=s.find('c:technique_common/c:accessor',NS)
            if a is None or ac is None: continue
            values=list(map(float,a.text.split()))
            stride=int(ac.get('stride','1')); offset=int(ac.get('offset','0')); count=int(ac.get('count'))
            sources[s.get('id')]=[values[offset+i*stride:offset+(i+1)*stride] for i in range(count)]
        vertmap={}
        for v in m.findall('c:vertices',NS):
            pos=next(x for x in v.findall('c:input',NS) if x.get('semantic')=='POSITION')
            vertmap[v.get('id')]=sources[pos.get('source').lstrip('#')]
        tris=m.findall('c:triangles',NS)
        unsupported=[x for x in m if x.tag.split('}')[-1] in ('polylist','polygons','trifans','tristrips','lines','linestrips')]
        assert not unsupported and tris, path
        parts=[]
        for tri in tris:
            inputs=tri.findall('c:input',NS); stride=1+max(int(x.get('offset','0')) for x in inputs)
            vi=next(x for x in inputs if x.get('semantic')=='VERTEX')
            offset=int(vi.get('offset','0')); verts=vertmap[vi.get('source').lstrip('#')]
            raw=list(map(int,tri.findtext('c:p',namespaces=NS).split()))
            assert len(raw)==int(tri.get('count'))*3*stride
            ix=raw[offset::stride]; faces=[tuple(ix[i:i+3]) for i in range(0,len(ix),3)]
            assert all(0<=j<len(verts) for face in faces for j in face)
            parts.append((verts,faces))
        geometries[g.get('id')]=parts
    vs=r.find('c:scene/c:instance_visual_scene',NS).get('url').lstrip('#')
    scene=next(v for v in r.findall('c:library_visual_scenes/c:visual_scene',NS) if v.get('id')==vs)
    vertices=[]; faces=[]; instances=0
    def visit(node,parent):
        nonlocal instances
        tf=parent.copy()
        for c in node:
            tag=c.tag.split('}')[-1]
            if tag=='matrix':
                f=list(map(float,c.text.split())); assert len(f)==16
                tf=tf@Matrix([f[i:i+4] for i in range(0,16,4)])
            elif tag in ('translate','rotate','scale','lookat','skew'):
                raise ValueError('unsupported node transform '+tag)
        for inst in node.findall('c:instance_geometry',NS):
            instances+=1
            for v,f in geometries[inst.get('url').lstrip('#')]:
                k=len(vertices); vertices.extend(tf@Vector(p[:3]) for p in v)
                faces.extend(tuple(k+j for j in face) for face in f)
        for child in node.findall('c:node',NS): visit(child,tf)
    for node in scene.findall('c:node',NS):visit(node,I)
    assert vertices and faces
    assert all(math.isfinite(x) for v in vertices for x in v)
    assert max(abs(x) for v in vertices for x in v)<1
    return vertices,faces,instances

def collection(name):
    c=bpy.data.collections.new(name);bpy.context.scene.collection.children.link(c);return c
mechanical=collection('01 · Joel geometry (MIT snapshot)')
rigcol=collection('02 · Original URDF articulation')
markers=collection('03 · R001 emitter hypotheses — not measured')
stage=collection('04 · Presentation (nonmechanical)')
def material(name,color,metal=0.0):
    m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*color,1);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=.35
    return m
metal=material('Panel · approximate aluminium',(.62,.69,.73),.65)
black=material('Servo · approximate graphite',(.055,.065,.075))
acrylic=material('Acrylic · approximate',(.18,.30,.34),.1)
eye=material('Ultrasonic module · approximate',(.18,.40,.48),.3)
def pickmat(path):
    return black if path=='motor.dae' else acrylic if path=='acrylic.dae' else eye if path=='eyes.dae' else metal
tree=ET.parse(UP/'urdf/pidog.urdf').getroot()
links={e.get('name'):e for e in tree.findall('link')}
joints={e.find('child').get('link'):e for e in tree.findall('joint')}
roots=set(links)-set(joints)
assert len(roots)==1,roots
root=roots.pop()
moving=[j for j in joints.values() if j.get('type')=='revolute']
assert len(moving)==12
hips=[j for j in moving if j.get('name').startswith('body_to_')]
assert len(hips)==4
hipcenter=sum((transform(j.find('origin')).translation for j in hips),Vector())/4
# Map source +Y forward / +X right to PONY +X forward / +Y left. Centroid translation only.
# Shared reference hip plane at 88 mm; no scale or deformation of upstream geometry.
align=Matrix.Translation(Vector((0,0,.088)))@Matrix.Rotation(-math.pi/2,4,'Z')@Matrix.Translation(-hipcenter)
frames={root:align}; nearest={root:'base_link'}
def frame(link):
    if link not in frames:
        j=joints[link]; p=j.find('parent').get('link')
        frames[link]=frame(p)@transform(j.find('origin'))
        nearest[link]=j.get('name') if j.get('type')=='revolute' else nearest[p]
    return frames[link]
for l in links:frame(l)
arm=bpy.data.armatures.new('Joel URDF exact joint axes');rig=bpy.data.objects.new('PONY · Joel hypothesis | 12 actuators',arm);rigcol.objects.link(rig);bpy.context.view_layer.objects.active=rig;rig.select_set(True);rig.show_in_front=True
bpy.ops.object.mode_set(mode='EDIT')
b=arm.edit_bones.new('base_link');b.head=(0,0,.088);b.tail=b.head+Vector((0,.025,0))
# Bone Y points along joint axis, with parent rest transforms preserved.
joint_records=[]
for j in moving:
    child=j.find('child').get('link');parent=j.find('parent').get('link');f=frames[child]
    axis=Vector(tuple(map(float,j.find('axis').get('xyz').split()))).normalized()
    axis_world=f.to_3x3()@axis
    b=arm.edit_bones.new(j.get('name'));b.head=f.translation;b.tail=b.head+axis_world*.014
    # armature roll need not equal link frame. Local Y exactly equals joint axis.
    b.align_roll(f.to_3x3()@Vector((1,0,0)) if abs(axis.x)<.9 else f.to_3x3()@Vector((0,1,0)))
    b.parent=arm.edit_bones[nearest[parent]];b.use_connect=False
    lim=j.find('limit')
    joint_records.append({'name':j.get('name'),'parent_link':parent,'child_link':child,'bone_parent':nearest[parent],'pivot_m':list(f.translation),'axis_world':list(axis_world),'limits_rad':[float(lim.get('lower')),float(lim.get('upper'))]})
bpy.ops.object.mode_set(mode='OBJECT')
for j in joint_records:
    p=rig.pose.bones[j['name']];p.rotation_mode='XYZ';p.lock_location=(True,)*3;p.lock_scale=(True,)*3;p.lock_rotation=(True,False,True)
    c=p.constraints.new('LIMIT_ROTATION');c.owner_space='LOCAL';c.use_limit_x=c.use_limit_y=c.use_limit_z=True;c.min_x=c.max_x=c.min_z=c.max_z=0;c.min_y,c.max_y=j['limits_rad']
rig['status']='Independent upstream model, not validated PiDog V2 geometry. No hardware commands.'
assets={};objects=[]
for link,l in links.items():
    for k,v in enumerate(l.findall('visual')):
        g=v.find('geometry/mesh')
        if g is None:continue
        path=(UP/'meshes'/Path(g.get('filename')).name)
        if path not in assets:
            verts,faces,instances=dae_mesh(path)
            mesh=bpy.data.meshes.new(path.stem+' | upstream DAE');mesh.from_pydata(verts,[],faces);mesh.update()
            mesh.materials.append(pickmat(path.name));assets[path]=(mesh,instances)
        mesh,instances=assets[path]
        o=bpy.data.objects.new(f'{link} | {path.stem}',mesh);mechanical.objects.link(o)
        tf=frames[link]@transform(v.find('origin'));o.matrix_world=tf
        o.parent=rig;o.parent_type='BONE';o.parent_bone=nearest[link];bpy.context.view_layer.update();o.matrix_world=tf
        o['upstream_mesh']=str(path.relative_to(ROOT));o['urdf_link']=link;o['source']='Joel-Baptista/pidog_ros2@1e207df';o['status']='approximate original upstream geometry, no V2 verification'
        objects.append((o,link,transform(v.find('origin'))))
# Model independently reconciled: R001 chest/HAT/Pi candidate points remain hypothesis only.
# Marker position uses common hip-centroid alignment; do not recompute the R001 occlusion atlas.
for e in json.loads((ROOT/'optics/r001/emitters.json').read_text()):
    o=bpy.data.objects.new(e['id'],None);markers.objects.link(o);o.empty_display_type='SPHERE';o.empty_display_size=.0025;o.location=Vector(e['world_m']);o['status']='R001 unmeasured candidate; may not coincide with Joel surfaces';o['normal']=e['normal'];o['group']=e['group'];o.show_name=False
markers.hide_render=True;markers.hide_viewport=True
# Independent analytic FK check against Blender visual transform at zero and a non-zero pattern.
def expected_frames(angle):
    vals={root:align}
    def f(l):
        if l not in vals:
            j=joints[l];v=f(j.find('parent').get('link'))@transform(j.find('origin'))
            if j.get('type')=='revolute':
                ax=Vector(tuple(map(float,j.find('axis').get('xyz').split())))
                v=v@Matrix.Rotation(angle[j.get('name')],4,ax)
            vals[l]=v
        return vals[l]
    for l in links:f(l)
    return vals
def fkcheck(angle):
    for name,a in angle.items():rig.pose.bones[name].rotation_euler.y=a
    bpy.context.view_layer.update()
    fs=expected_frames(angle);mx=0.0
    for o,l,local in objects:
        # Compare transformed points, not just pivots: catches rotational errors.
        truth=fs[l]@local
        for v in (Vector((0,0,0)),Vector((.015,0,0)),Vector((0,.015,0)),Vector((0,0,.015))):
            mx=max(mx,((o.matrix_world@v)-(truth@v)).length)
    assert mx<2e-6,mx
    return mx
zero={j['name']:0.0 for j in joint_records}
e0=fkcheck(zero);e1=fkcheck({name:(.15 if i%2 else -.22) for i,name in enumerate(zero)});fkcheck(zero)
# Compare four nominal hip locations + knee origins without pretending the frames are identical.
r001={x['name']:x for x in json.loads((ROOT/'optics/r001/joints.json').read_text())}
cross=[]
for j in hips:
    l=j.find('child').get('link');n=j.get('name')
    key=('f' if 'front' in n else 'h')+('l' if 'left' in n else 'r')+'_hip_joint'
    p=frames[l].translation-Vector((0,0,.088));ref=Vector(r001[key]['origin_mm'])/1000
    cross.append({'joint':key,'joel_mm':[round(x*1000,5) for x in p],'r001_mm':r001[key]['origin_mm'],'delta_mm':round((p-ref).length*1000,5)})
# Camera framing from actual zero-rest ensemble bounds; no claim of a physical standing pose.
bounds=[o.matrix_world@Vector(v) for o,l,local in objects for v in o.bound_box]
mins=Vector(tuple(min(v[i] for v in bounds) for i in range(3)));maxs=Vector(tuple(max(v[i] for v in bounds) for i in range(3)));center=(mins+maxs)/2
def stage_obj(o):
    for c in list(o.users_collection):c.objects.unlink(o)
    stage.objects.link(o)
bpy.ops.object.camera_add(location=center+Vector((.38,-.46,.30)));cam=bpy.context.object;stage_obj(cam);cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=max(maxs-mins)*1.6;bpy.context.scene.camera=cam
for offset,power,size in [((.32,-.25,.5),18,.3),((-.25,-.22,.35),12,.3),((.12,.42,.25),9,.2)]:
    bpy.ops.object.light_add(type='AREA',location=center+Vector(offset));o=bpy.context.object;stage_obj(o);o.data.energy=power;o.data.size=size;o.rotation_euler=(center-o.location).to_track_quat('-Z','Y').to_euler()
s=bpy.context.scene;s.unit_settings.system='METRIC';s.unit_settings.length_unit='MILLIMETERS';s.world=bpy.data.worlds.new('Studio');s.world.color=(.18,.18,.18);s.render.engine='CYCLES';s.cycles.samples=48;s.cycles.use_denoising=False;s.render.resolution_x=1100;s.render.resolution_y=850;s.render.resolution_percentage=100
bpy.ops.object.select_all(action='DESELECT');rig.select_set(True);bpy.context.view_layer.objects.active=rig
for screen in bpy.data.screens:
    for a in screen.areas:
        if a.type=='VIEW_3D':a.spaces.active.region_3d.view_distance=.42;a.spaces.active.region_3d.view_location=center;a.spaces.active.region_3d.view_rotation=cam.rotation_euler.to_quaternion()
receipt={'source_commit':'1e207df947c814a96358539da2b98d189b2f0d2e','root_link':root,'link_count':len(links),'joint_count':len(joints),'revolute_count':len(moving),'unique_mesh_files':len(assets),'visual_object_count':len(objects),'triangles_instanced':sum(len(o.data.polygons) for o,l,tf in objects),'max_fk_error_m_zero':e0,'max_fk_error_m_mixed':e1,'hip_crosscheck':cross,'upstream_bounds_mm':[[round(x*1000,3) for x in mins],[round(x*1000,3) for x in maxs]],'candidate_markers':len(markers.objects),'limits':'source URDF only; geometry and V2 correspondence unverified','render_pose':'zero-joint reference, not physical standing guarantee','joint_records':joint_records}
(OUT/'joel_model_receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
s.render.filepath='//joel_reference_preview.png'
notice=bpy.data.texts.new('NOTICE.txt')
notice.write("PONY  |  Mechanical reference\nAdapted from Joel-Baptista/pidog_ros2, commit 1e207df947c814a96358539da2b98d189b2f0d2e.\n\n"+(UP.parent/'LICENSE').read_text())
bpy.ops.wm.save_as_mainfile(compress=True,filepath=str(OUT/'PONY_Joel_Reference_R002.blend'))
print('ASSEMBLY PASS',len(objects),len(assets),e0,e1,flush=True)
bpy.ops.render.render(write_still=True)
