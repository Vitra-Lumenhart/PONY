"""Import a locally acquired Pi 4 CAD mesh (GLB, exported in meters).
blender -b model/PONY_Joel_Reference_R002.blend --python-exit-code 1 --python model/import_pi4_r003.py -- /path/pi4.glb
Placement is a provisional chassis-envelope registration, not measured mounting-hole alignment.
"""
import bpy, sys, math
from pathlib import Path
from mathutils import Vector, Matrix
args=sys.argv[sys.argv.index('--')+1:]
if len(args)!=1: raise ValueError('Supply one GLB exported in meters')
path=Path(args[0]).resolve()
assert path.is_file() and path.suffix.lower()=='.glb'
rig=next(o for o in bpy.data.objects if o.type=='ARMATURE' and 'base_link' in o.pose.bones)
body=next(o for o in bpy.data.objects if o.type=='MESH' and o.get('urdf_link')=='body')
bpy.context.view_layer.update()
bb=[body.matrix_world@Vector(v) for v in body.bound_box]
center=Vector(tuple((min(v[i] for v in bb)+max(v[i] for v in bb))/2 for i in range(3)))
top=max(v.z for v in bb)
before=set(bpy.data.objects)
bpy.ops.import_scene.gltf(filepath=str(path))
new=set(bpy.data.objects)-before
meshes=[o for o in new if o.type=='MESH']
assert meshes,'No mesh imported'
bpy.context.view_layer.update()
points=[o.matrix_world@Vector(v) for o in meshes for v in o.bound_box]
lo=Vector(tuple(min(v[i] for v in points) for i in range(3)))
hi=Vector(tuple(max(v[i] for v in points) for i in range(3)))
dims=hi-lo
assert .075<max(dims.x,dims.y)<.100 and .045<min(dims.x,dims.y)<.070 and .008<dims.z<.030, f'Unexpected CAD dimensions in meters: {dims}'
rot=Matrix.Rotation(math.pi/2 if dims.y>dims.x else 0,4,'Z')
points=[rot@p for p in points]
mid=Vector(((min(p.x for p in points)+max(p.x for p in points))/2,(min(p.y for p in points)+max(p.y for p in points))/2,min(p.z for p in points)))
tf=Matrix.Translation(Vector((center.x,center.y,top+.003))-mid)@rot
col=bpy.data.collections.new('05 · Pi 4 CAD — provisional placement')
bpy.context.scene.collection.children.link(col)
worlds={o:tf@o.matrix_world.copy() for o in meshes}
for o in meshes:
    for c in list(o.users_collection): c.objects.unlink(o)
    col.objects.link(o)
    o.parent=rig
    o.parent_type='BONE'
    o.parent_bone='base_link'
    bpy.context.view_layer.update()
    o.matrix_world=worlds[o]
    o['status']='Unmeasured envelope placement; connector orientation and mounting holes pending'
for o in new-set(meshes): bpy.data.objects.remove(o,do_unlink=True)
bpy.context.view_layer.update()
out=Path(bpy.data.filepath).with_name('PONY_Joel_Reference_R003_PI4.blend')
bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=True)
print('PI4 IMPORT COMPLETE',out,'source envelope mm',tuple(round(x*1000,2) for x in dims))
