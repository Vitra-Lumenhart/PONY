"""Read-only check of the saved R002 model (run with --disable-autoexec)."""
import bpy,json,math
from pathlib import Path
p=Path(__file__).resolve().parent
r=json.loads((p/'joel_model_receipt.json').read_text())
rig=next(o for o in bpy.data.objects if o.type=='ARMATURE')
assert len(rig.data.bones)==13
assert len([o for o in bpy.data.objects if o.type=='MESH' and 'urdf_link' in o])==r['visual_object_count']==31
for j in r['joint_records']:
    b=rig.data.bones[j['name']]
    assert (b.parent.name if b.parent else None)==j['bone_parent']
    assert all(abs(a-c)<1e-6 for a,c in zip(b.head_local,j['pivot_m']))
    axis=(b.tail_local-b.head_local).normalized()
    assert all(abs(a-c)<1e-5 for a,c in zip(axis,j['axis_world']))
    assert rig.pose.bones[b.name].lock_rotation[:]==(True,False,True)
assert len([o for o in bpy.data.objects if o.type=='EMPTY' and 'R001 unmeasured' in o.get('status','')])==18
print('SAVED MODEL PASS | 13 bones, 12 revolute, 31 merged visual links, 18 hidden hypotheses')
