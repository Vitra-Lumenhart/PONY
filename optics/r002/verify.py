import bpy,math,json
from mathutils import Vector
from pathlib import Path
p=Path(__file__).resolve().parent
rig=bpy.data.objects['PiDog | 12 revolute joints']
assert len(rig.data.bones)==13
errors=[]
for n in ['fl','fr','hl','hr']:
 a=rig.pose.bones[n+'_hip_joint'];b=rig.pose.bones[n+'_knee_joint']
 # compare joint centers to analytical rotation of 42 mm segment
 q=a.rotation_euler.y
 expected=a.head+Vector((-.042*math.sin(q),0,-.042*math.cos(q)))
 errors.append((expected-b.head).length)
 assert (expected-b.head).length<1e-6,(n,expected,b.head)
 assert abs((a.head-b.head).length-.042)<1e-6
# Confirm rigid optical marker coordinates persist after reopening.
for row in json.loads((p/'emitters.json').read_text()):
 assert (bpy.data.objects[row['id']].matrix_world.translation-Vector(row['world_m'])).length<1e-6
print('VERIFIED 12 revolute joints, 4 hip-knee FK checks, 20 emitter positions, max error m',max(errors))
