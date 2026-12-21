"""Original V2 reference reconstruction. No hardware or network interface."""
import bpy, math, json, random, csv, gzip, os
from mathutils import Vector, Matrix
from pathlib import Path
OUT=Path(__file__).resolve().parent
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
for c in list(bpy.data.collections):
    if not c.objects and not c.children: bpy.data.collections.remove(c)
scene=bpy.context.scene
scene.unit_settings.system='METRIC'; scene.unit_settings.length_unit='MILLIMETERS'
def coll(name):
    c=bpy.data.collections.new(name); scene.collection.children.link(c); return c
parts=coll('01 | Mechanical assemblies — estimated profiles'); optical=coll('02 | Emitters — provisional surveyed locations'); rigcol=coll('03 | Kinematic authority'); stage=coll('04 | Presentation only')
def mat(name,color,metal=0,emit=0):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1);m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF'); p.inputs['Base Color'].default_value=(*color,1);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=.33
    if emit: p.inputs['Emission Color'].default_value=(*color,1);p.inputs['Emission Strength'].default_value=emit
    return m
silver=mat('Brushed aluminium',(.71,.76,.8),.75); graphite=mat('Servo case',(.055,.068,.082)); pcb=mat('Blue PCB',(.018,.15,.36)); green=mat('Pi PCB',(.035,.27,.11)); gold=mat('Brass',(.75,.49,.13),.75); rubber=mat('Rubber',(.025,.027,.031)); white=mat('RGB PCB',(.83,.84,.78)); red=mat('RED provisional',(.95,.035,.025),emit=3); grn=mat('GREEN provisional',(.025,.9,.2),emit=3); aqua=mat('RGB sample cyan',(.03,.8,.92),emit=3); offwhite=mat('White polymer',(.86,.85,.81)); black=mat('Camera glass',(.013,.025,.038),.45)
def T(p):return Matrix.Translation(Vector(p)/1000)
def R(axis,deg): return Matrix.Rotation(math.radians(deg),4,axis)
root=T((0,0,88))
frames={'base_link':root}; joints=[]; attach={}
def joint(n,parent,at,axis,offset=0,lim=(-90,90),pin=None):
    f=frames[parent]@T(at)@(R('Y',offset) if offset else Matrix.Identity(4))
    frames[n]=f;joints.append(dict(name=n,parent=parent,origin_mm=at,axis=axis,offset_deg=offset,limits_deg=lim,pin=pin));return n
for name,x,y,pins in [('fl',58.5,49,(2,3)),('fr',58.5,-49,(7,8)),('hl',-58.5,49,(0,1)),('hr',-58.5,-49,(10,11))]:
    joint(name+'_hip_joint','base_link',(x,y,0),'Y',pin=pins[0])
    joint(name+'_knee_joint',name+'_hip_joint',(0,0,-42),'Y',-90,pin=pins[1])
joint('head_yaw_joint','base_link',(68.5,0,15),'Z',lim=(-90,90),pin=4)
joint('head_roll_joint','head_yaw_joint',(0,0,0),'X',lim=(-70,70),pin=6)
joint('head_pitch_joint','head_roll_joint',(0,0,0),'Y',45,lim=(-45,30),pin=5)
joint('tail_joint','base_link',(-68.5,0,20),'Y',pin=9)
arm=bpy.data.armatures.new('PiDog 12 actuator skeleton'); rig=bpy.data.objects.new('PiDog | 12 revolute joints',arm);rigcol.objects.link(rig);bpy.context.view_layer.objects.active=rig;rig.select_set(True);rig.show_in_front=True
bpy.ops.object.mode_set(mode='EDIT')
b=arm.edit_bones.new('base_link');b.head=root.translation;b.tail=b.head+Vector((.022,0,0))
for j in joints:
    f=frames[j['name']]; b=arm.edit_bones.new(j['name']);b.head=f.translation
    axis=Vector(tuple(float(k==j['axis']) for k in 'XYZ'))
    b.tail=b.head+f.to_3x3()@axis*.013
    b.align_roll(f.to_3x3()@Vector((0,0,1) if j['axis']!='Z' else (1,0,0)))
    b.parent=arm.edit_bones[j['parent']];b.use_connect=False
bpy.ops.object.mode_set(mode='OBJECT')
for j in joints:
    p=rig.pose.bones[j['name']];p.rotation_mode='XYZ';p.lock_location=(True,)*3;p.lock_scale=(True,)*3;p.lock_rotation=(True,False,True);p['PWM_channel']=j['pin'];p['software_min_deg']=j['limits_deg'][0];p['software_max_deg']=j['limits_deg'][1]
    con=p.constraints.new('LIMIT_ROTATION');con.owner_space='LOCAL';con.use_limit_x=con.use_limit_y=con.use_limit_z=True;con.min_x=con.max_x=con.min_z=con.max_z=0;con.min_y,con.max_y=map(math.radians,j['limits_deg'])
rig['SOURCE']='Chou URDF conventions; body and limb dimensions from factory kinematics; not fitted to individual hardware'
def finish(o,name,bone,tf,m,collection=parts):
    o.name=name
    for c in list(o.users_collection):c.objects.unlink(o)
    collection.objects.link(o);o.data.materials.append(m);o.matrix_world=frames[bone]@tf
    world=o.matrix_world.copy();o.parent=rig;o.parent_type='BONE';o.parent_bone=bone;bpy.context.view_layer.update();o.matrix_world=world
    o['geometry_status']='estimated visual reconstruction; not manufacturing CAD';return o
def box(name,bone,p,size,m,rot=None,bevel=.6,collection=parts):
    bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.dimensions=Vector(size)/1000;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bevel:
        mod=o.modifiers.new('Edge break','BEVEL');mod.width=bevel/1000;mod.segments=2
    return finish(o,name,bone,T(p)@(rot or Matrix.Identity(4)),m,collection)
def cylinder(name,bone,p,r,depth,m,rot=None,collection=parts):
    bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=r/1000,depth=depth/1000);return finish(bpy.context.object,name,bone,T(p)@(rot or Matrix.Identity(4)),m,collection)
def plate(name,bone,outline,y,thick=1.6,m=silver):
    # X/Z polygon extruded in Y; individual estimated structural panel
    verts=[(x/1000,(y+d)/1000,z/1000) for d in [-thick/2,thick/2] for x,z in outline];n=len(outline)
    faces=[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    mesh=bpy.data.meshes.new(name);mesh.from_pydata(verts,[],faces);mesh.update();o=bpy.data.objects.new(name,mesh);parts.objects.link(o);return finish(o,name,bone,Matrix.Identity(4),m)
def bolt(name,bone,p,orient=None):return cylinder(name,bone,p,2.2,1.4,gold,orient)
base='base_link'
box('A | main tray',base,(0,0,12),(145,76,2),silver)
for sign in [-1,1]:
    plate('E | elongated side cheek '+str(sign),base,[(-73,12),(-66,-10),(-49,-15),(-35,-10),(35,-10),(49,-15),(66,-10),(73,12),(66,18),(-66,18)],sign*39)
    for x in (-58.5,58.5):bolt('Side plate axle fastener',base,(x,sign*40,0),R('X',90))
box('F | rear sloping cover',base,(-69,0,7),(48,65,1.7),silver,R('Y',-57))
box('G | chest carrier',base,(72,0,0),(19,71,2),silver,R('Y',-62))
box('H | battery retention plate',base,(0,0,-13),(65,45,1.7),silver)
box('Battery pack',base,(-2,0,-.5),(68,39,22),mat('Battery shrink wrap',(.045,.23,.63)))
box('Sound direction PCB',base,(0,0,15),(66,53,1.6),pcb)
for x in [-30,30]:
    for y in [-24,24]:
        cylinder('Board standoff',base,(x,y,22),2.5,12,gold)
box('Raspberry Pi 4 | board',base,(0,0,29),(85,56,1.6),green)
for x,y in [(-36,-18),(-36,3),(-36,20)]:box('Pi metal USB/Ethernet connector',base,(x,y,35),(13,14,11),silver)
box('Pi SoC heat sink',base,(4,0,34),(17,17,7),graphite)
for x in [-30,30]:
    for y in [-24,24]:cylinder('HAT standoff',base,(x,y,39),2.5,18,gold)
box('Robot HAT 5 | PCB',base,(0,0,49),(85,56,1.6),pcb)
box('HAT speaker enclosure',base,(-28,0,54),(23,23,7),offwhite)
cylinder('Speaker cone',base,(-28,0,58),9,1,graphite)
for i in range(12):
    box('PWM header %02d'%i,base,(-31+i*5.3,23,53),(4,5,5),rubber)
    for yy in (21.5,23,24.5):cylinder('Header pin',base,(-31+i*5.3,yy,56),.45,3,gold)
box('HAT power switch',base,(33,-20,53),(7,5,6),graphite)
box('IMU module',base,(-50,0,-9),(21,17,2),pcb)
for j in joints[:8:2]:
    n=j['name'];k=n.replace('hip','knee');side=1 if n[:2] in ('fl','hl') else -1
    # Servo stator belongs to parent link, horn belongs to moving link.
    x,y,z=j['origin_mm'];box(n+' | hip servo',base,(x,y-side*9,-8),(24,13,27),graphite)
    cylinder(n+' | horn',n,(0,side*2,0),6,2,gold,R('X',90))
    plate(n+' | C thigh plate',n,[(-8,6),(7,6),(10,-9),(8,-34),(5,-47),(-5,-47),(-9,-35),(-10,-9)],side*4)
    box(k+' | knee servo',n,(0,side*11,-37),(23,13,25),graphite)
    cylinder(k+' | horn',k,(0,side*2,0),5.7,2,gold,R('X',90))
    plate(k+' | D shin plate',k,[(-8,5),(8,5),(11,-8),(8,-28),(5,-68),(2,-76),(-3,-78),(-6,-69),(-8,-28),(-11,-8)],side*4)
    plate(k+' | mirrored shin cheek',k,[(-7,4),(7,4),(8,-12),(5,-68),(1,-77),(-3,-77),(-6,-68),(-8,-12)],side*9)
    for z in (-12,-32,-57):cylinder('Shin spacer',k,(0,side*6.5,z),1.6,5,gold,R('X',90))
    box('Foot rubber cap',k,(0,side*6,-75),(13,13,9),rubber,bevel=2)
# Neck / head. Joint axes retained exactly; offsets outside upstream are visual only.
box('I | neck mount',base,(66,0,19),(15,29,2),silver)
box('Yaw stator',base,(67,0,27),(22,13,23),graphite)
box('J | yaw bracket','head_yaw_joint',(0,0,8),(25,27,2),silver)
box('Roll stator','head_yaw_joint',(5,0,12),(22,14,25),graphite)
box('K/L | neck arms left','head_roll_joint',(8,13,8),(26,2,19),silver)
box('K/L | neck arms right','head_roll_joint',(8,-13,8),(26,2,19),silver)
box('Pitch stator','head_roll_joint',(10,0,9),(23,13,25),graphite)
head='head_pitch_joint'
box('M/N | head bracket',head,(15,0,0),(32,35,2),silver)
box('O | side cheek L',head,(20,22,4),(40,1.6,29),silver)
box('O | side cheek R',head,(20,-22,4),(40,1.6,29),silver)
box('P | nose camera mount',head,(39,0,5),(2,43,32),silver)
box('Camera PCB',head,(42,0,-1),(2,20,20),pcb)
cylinder('Camera lens',head,(45,0,-1),5,5,black,R('Y',90))
box('Q | ultrasonic mount',head,(33,0,24),(2,45,17),silver)
for y in [-13,13]:
    cylinder('Ultrasonic transducer',head,(36,y,25),8,9,silver,R('Y',90));cylinder('Ultrasonic grille',head,(41,y,25),6.6,1,graphite,R('Y',90))
box('Touch PCB',head,(19,0,20),(29,33,1.6),pcb)
box('Tail servo stator',base,(-65,0,17),(22,13,25),graphite)
box('B | tail horn / plate','tail_joint',(-20,0,0),(43,9,2),silver,bevel=1)
cylinder('Tail pivot hub','tail_joint',(0,0,0),5,4,gold,R('X',90))
# Chest row geometry and indicator candidates. Unknown exact positions are NOT calibration facts.
leds=[]
def led(name,xyz,normal,group,size,m,turn=None):
    o=box(name,base,xyz,size,m,turn,bevel=.2,collection=optical);o['geometry_status']='candidate position — survey required';o['group']=group
    leds.append((o,Vector(normal),group,xyz));return o
# R001 carrier was rotated -62 deg around Y with its short dimension along Z.
# For a board with its short dimension along X, the parallel orientation is +28 deg.
# This is a hypothesis derived from the R001 carrier, NOT a measured hardware angle.
chestrot=R('Y',28)
n=chestrot.to_3x3()@Vector((1,0,0))
bc=Vector((72,0,0))+n*2.1
box('11-channel RGB chest board',base,bc,(1.6,67,8),white,chestrot)
for i in range(11):
    pos=bc+n*1.2+Vector((0,(i-5)*5.6,0))
    led('RGB chest candidate %02d'%(i+1),pos,n,'chest',(1.0,3.5,3.5),aqua,chestrot)
for name,x,y,m in [('CHG',32,-22,red),('PWR',26,-22,grn),('BAT1',20,-22,grn),('BAT2',16,-22,grn),('USER',-2,19,red)]:
    led('HAT '+name+' candidate',(x,y,50.4),(0,0,1),'hat',(1.6,1.0,.8),m)
for name,x,y,m in [('PWR',-37,-25,red),('ACT',-34,-25,grn)]:led('Pi '+name+' candidate',(x,y,30.2),(0,0,1),'pi',(1.6,1,.8),m)
# Ethernet physical locations are candidate positions on a rear-facing port proxy.
# Link/activity indicators are passive and Pony is currently on Wi-Fi.
led('Pi ETH LINK candidate',(-43,-21,37),(-1,0,0),'ethernet',(.8,1.6,1.0),grn)
led('Pi ETH ACT candidate',(-43,-15,37),(-1,0,0),'ethernet',(.8,1.6,1.0),mat('ETH amber proxy',(.9,.45,.03),emit=3))
# Simulation-only neutral pose using independent IK formula, no hardware commands.
for j in joints[:8:2]:
    y,z=(0,80) if j['name'].startswith('f') else (20,75)
    u=math.hypot(y,z);be=math.acos((76**2+42**2-u*u)/(2*76*42));al=math.acos((42**2+u*u-76**2)/(2*42*u))+math.atan2(y,z)
    rig.pose.bones[j['name']].rotation_euler.y=al;rig.pose.bones[j['name'].replace('hip','knee')].rotation_euler.y=be-math.pi/2
rig.pose.bones[head].rotation_euler.y=-math.pi/4 # visual level display; not hardware zero
bpy.context.view_layer.update()
# Reference point table and pose atlas. No photos or real-world camera assumptions.
data=[]
for o,n,group,xyz in leds:
    pos=o.matrix_world.translation
    data.append(dict(id=o.name,group=group,link='base_link',candidate_local_mm=list(xyz),world_m=list(pos),normal=list(n),status='unmeasured',material=o.active_material.name))
(OUT/'emitters.json').write_text(json.dumps(data,indent=2))
(OUT/'joints.json').write_text(json.dumps(joints,indent=2))
rng=random.Random(20261221); dg=bpy.context.evaluated_depsgraph_get();center=Vector((0,0,.09)); N=4096
with gzip.open(OUT/'optical_atlas.csv.gz','wt',newline='') as f:
    w=csv.writer(f);w.writerow(['view_id','azimuth_deg','elevation_deg','roll_deg','distance_m','focal_mm','focus_m','f_number','led_id','u_norm','v_norm','depth_m','cos_emission','relative_flux','coc_px_1920','visible','reason'])
    for k in range(N):
        az=rng.uniform(-math.pi,math.pi);el=math.asin(rng.uniform(-1,1));roll=rng.uniform(-math.pi,math.pi)
        dist=math.exp(rng.uniform(math.log(.25),math.log(5))); fl=rng.uniform(3,18);focus=math.exp(rng.uniform(math.log(.2),math.log(8)));ap=rng.uniform(1.8,8)
        direction=Vector((math.cos(el)*math.cos(az),math.cos(el)*math.sin(az),math.sin(el)));cam=center+direction*dist;forward=-direction
        right=forward.cross(Vector((0,0,1))).normalized();up=right.cross(forward).normalized();right,up=right*math.cos(roll)+up*math.sin(roll),-right*math.sin(roll)+up*math.cos(roll)
        # reference 6.4x3.6 mm sensor, ideal pinhole, normalized coordinates.
        for (o,n,group,xyz),d in zip(leds,data):
            p=Vector(d['world_m']);delta=p-cam;depth=delta.dot(forward);u=.5+fl/6.4*delta.dot(right)/depth;v=.5-fl/3.6*delta.dot(up)/depth
            cosine=n.dot(-delta.normalized()); flux=max(0,cosine)/(delta.length**2)
            # thin lens image plane defocus, no sensor bloom/ISP/noise yet
            fo=fl/1000;s=delta.length
            image_s=fo*s/(s-fo);image_focus=fo*focus/(focus-fo);coc=fo/ap*abs(image_focus-image_s)/image_s*1920/.0064
            reason='visible'
            if not (0<=u<=1 and 0<=v<=1): reason='out_of_frame'
            elif cosine<=0:reason='backface'
            else:
                hit,loc,normal,index,obj,matr=scene.ray_cast(dg,cam,delta.normalized(),distance=delta.length+.0001)
                if hit and obj.original!=o and (loc-p).length>.001:reason='occluded'
            w.writerow([k,*[round(math.degrees(a),4) for a in (az,el,roll)],*[round(a,6) for a in (dist,fl,focus,ap)],o.name,*[round(a,6) for a in (u,v,depth,cosine,flux,coc)],int(reason=='visible'),reason])
# Presentation camera and lights added after atlas so no ground/studio occluders.
def stage_obj(o):
    for c in list(o.users_collection):c.objects.unlink(o)
    stage.objects.link(o)
bpy.ops.object.camera_add(location=(.37,-.41,.28));cam=bpy.context.object;stage_obj(cam);cam.rotation_euler=(Vector((0,0,.09))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=.35;scene.camera=cam
for p,power,size in [((.2,-.3,.4),65,.25),((-.2,.2,.3),45,.25),((.3,.25,.2),25,.2)]:
    bpy.ops.object.light_add(type='AREA',location=p);o=bpy.context.object;stage_obj(o);o.data.energy=power*.13;o.data.shape='DISK';o.data.size=size;o.rotation_euler=(Vector((0,0,.08))-o.location).to_track_quat('-Z','Y').to_euler()
scene.world.color=(.12,.12,.12)
scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=32;scene.cycles.use_denoising=False;scene.render.resolution_x=1280;scene.render.resolution_y=900;scene.render.resolution_percentage=75
scene.view_settings.view_transform='AgX'
# Verify 12 revolute bones, 20 emitter candidates, fixed geometry dimensions.
assert len(joints)==12 and len(leds)==20
bpy.ops.object.select_all(action='DESELECT');rig.select_set(True);bpy.context.view_layer.objects.active=rig
for a in bpy.context.screen.areas:
    if a.type=='VIEW_3D':
        a.spaces.active.region_3d.view_distance=.43;a.spaces.active.region_3d.view_location=(0,0,.09);a.spaces.active.region_3d.view_rotation=cam.rotation_euler.to_quaternion()
scene.render.filepath='//preview.png'
bpy.ops.wm.save_as_mainfile(compress=True,filepath=str(OUT/'PiDog_V2_Reference_R002.blend'))
bpy.ops.render.render(write_still=True)
print('BUILD PASS',len(joints),len(leds),N)
