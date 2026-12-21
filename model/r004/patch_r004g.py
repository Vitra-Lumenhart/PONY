"""R004G: five owner/photo-driven marker corrections only.
Keep R004F geometry and animation; save a separate review scene and JSON receipt.
"""
import argparse,json,math,sys
from pathlib import Path
import bpy
from mathutils import Vector

parser=argparse.ArgumentParser()
parser.add_argument("--output",required=True)
args=parser.parse_args(sys.argv[sys.argv.index("--")+1:])
src=Path(bpy.data.filepath).resolve()
out=Path(args.output).resolve()
if not src.name.endswith("R004F.blend") or src==out or out.exists():
    raise RuntimeError("Expected R004F input and unused output path")
s=bpy.context.scene
rig=next(o for o in s.objects if o.type=="ARMATURE" and "base_link" in o.pose.bones)
M=bpy.data.collections.get("R004E - spherical LED inspection markers")
if not M: raise RuntimeError("Expected R004E marker collection")
action=rig.animation_data.action if rig.animation_data else None
if action is None: raise RuntimeError("Expected R004F walk action")
frame=s.frame_current
def curves(a):
    if hasattr(a,"fcurves"):
        try:
            f=list(a.fcurves)
            if f:return f
        except (AttributeError,RuntimeError):pass
    return [fc for l in a.layers for st in l.strips for bag in st.channelbags for fc in bag.fcurves]
def signature():
    return [(fc.data_path,fc.array_index,[(tuple(k.co),k.interpolation) for k in fc.keyframe_points],
             tuple(m.type for m in fc.modifiers)) for fc in curves(action)]
sig=signature()
assert len(sig)==8, "R004F eight-channel walk not found"
bpy.context.view_layer.update()
def bounds(o):
    v=[o.matrix_world@Vector(x)*1000 for x in o.bound_box]
    return Vector([min(x[i] for x in v) for i in range(3)]),Vector([max(x[i] for x in v) for i in range(3)])
def find_marker(id):
    found=[o for o in M.objects if o.get("emitter_id")==id and not o.hide_viewport]
    if len(found)!=1: raise RuntimeError(f"Expected one active {id}, got {len(found)}")
    return found[0]
def find_board(prefix):
    found=[o for o in s.objects if o.type=="MESH" and o.name.startswith(prefix)]
    if len(found)!=1: raise RuntimeError(f"Expected one {prefix}: {len(found)}")
    return found[0]

# Require stable board frames: these are the R004E longitudinal/vertical envelopes.
sound=find_board("Sound Direction Sensor - provisional longitudinal PCB")
imu=find_board("6-DOF IMU - provisional vertical PCB")
sl,sh=bounds(sound);il,ih=bounds(imu)
assert abs((sh.x-sl.x)-64)<1 and abs((sh.y-sl.y)-55)<1
assert abs((ih.x-il.x)-20)<1 and abs((ih.z-il.z)-20)<1
receipt={"revision":"R004G","source":src.name,"units":"mm; +X fore, +Y port, +Z up",
         "method":"owner observations and normalized close-up photo footprints; model-space registration, not physical measurements",
         "marker_changes":[]}
def update(id, xyz, reason):
    o=find_marker(id);before=o.matrix_world.translation*1000
    xyz=Vector(xyz);w=o.matrix_world.copy();w.translation=xyz*.001;o.matrix_world=w
    o["source"]=reason;o["provisional"]=True
    bpy.context.view_layer.update()
    actual=o.matrix_world.translation*1000
    assert (actual-xyz).length<.02,(id,actual,xyz)
    assert o.type=="MESH" and o.hide_render
    receipt["marker_changes"].append({"id":id,"previous_mm":[round(x,4) for x in before],
        "new_mm":[round(x,4) for x in actual],"source":reason,"provisional":True})
    return o

# Pi: retain the forward edge established in R004F; move BOTH inward of the
# fore-port stanchion center, with red outboard relative to green, not the stanchion.
# R004D stanchion axis and radius; previous marker balls have radius 1.8 mm.
stanchion_xy=(41.293,24.4545);stanchion_r=2.5
pi_locations={"PI_PWR":20.3,"PI_ACT":16.5}
clearances={}
for id,y in pi_locations.items():
    o=find_marker(id);a,b=bounds(o);radius=max(b-a)/2
    p=o.matrix_world.translation*1000
    center_distance=math.hypot(p.x-stanchion_xy[0],y-stanchion_xy[1])
    clearance=center_distance-stanchion_r-radius
    assert y<stanchion_xy[1] and clearance>.35,(id,clearance)
    update(id,(p.x,y,p.z),"owner: forward edge preserved, both markers inboard of forward-port stanchion; measured model clearance")
    clearances[id]=round(clearance,3)
assert abs(pi_locations["PI_PWR"]-pi_locations["PI_ACT"])>=3.6
receipt["Pi_stanchion_clearance_mm"]=clearances
receipt["Pi_stanchion_model_xy_mm"]=list(stanchion_xy)

# Photos show D1 near the upper-right/aft edge and D2 near lower-right/aft edge.
# In a top view with fore pointing left, image-down is port. The owner observed
# red on starboard and green on port. Map normalized photo coordinates into
# the existing longitudinal PCB envelope; no imported photograph/texture.
# Approx photo dimensions 800 x 695 px. D1 ~(770,170), D2 ~(778,505).
photo_sound={"SOUND_R":(770/800,170/695),"SOUND_G":(778/800,505/695)}
for id,(u,v) in photo_sound.items():
    x=sh.x-u*(sh.x-sl.x)
    y=sl.y+v*(sh.y-sl.y)
    z=sh.z+.25
    update(id,(x,y,z),"photo D1/D2 normalized registration (aft edge = photo right); owner color/side, dimensions provisional")
receipt["sound_photo_fractions_uv"]=photo_sound

# Looking squarely at the +Y (port) face, screen-right is -X, up is +Z.
# User's 600x522 photo: PWR LED center near (218,373) in the lower-left
# component row. Map normalized position to existing 20x20 envelope.
u,v=218/600,373/522
imuz=ih.z-v*(ih.z-il.z)
imux=ih.x-u*(ih.x-il.x)
update("IMU_PWR",(imux,ih.y+.3,imuz),
       "owner close-up: PWR package at lower left of outward-facing SH3001 PCB; dimensions/pose provisional")
receipt["IMU_photo_fractions_uv"]=[u,v]

# Same objects, rig motion, curve keys/modifiers and timeline. No new render lights.
assert rig.animation_data.action==action and signature()==sig and s.frame_current==frame
receipt["animation"]={"action":action.name,"channels":len(sig),"frame_start":s.frame_start,"frame_end":s.frame_end,
                      "preserved":True,"frame_current":frame}
assert len(receipt["marker_changes"])==5
out.parent.mkdir(parents=True,exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=str(out))
out.with_suffix(".json").write_text(json.dumps(receipt,indent=2)+"\n")
print("PASS R004G: 5 existing markers relocated; R004F action unchanged; Pi marker radial clearance mm",clearances)
