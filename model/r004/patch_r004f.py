"""Owner-reviewed LED corrections, documented sensor envelopes, native SDK walk.
Blender only; no hardware, no networking, no destructive mesh edits.
"""
import bpy, argparse, math, json, sys, re
from pathlib import Path
from mathutils import Vector
p=argparse.ArgumentParser()
p.add_argument("--output",required=True)
p.add_argument("--gait",required=True)
p.add_argument("--speed",type=float,default=50.0)
args=p.parse_args(sys.argv[sys.argv.index("--")+1:])
src=Path(bpy.data.filepath).resolve(); out=Path(args.output).resolve()
if not src.name.endswith("R004E.blend") or out.exists() or src==out:
    raise RuntimeError("Open R004E and select an unused output path")
if not 0<args.speed<=100: raise ValueError("Preview speed must be 0..100")
s=bpy.context.scene
rig=next(o for o in s.objects if o.type=="ARMATURE" and "base_link" in o.pose.bones)
C=bpy.data.collections.get("R004E - electronics")
M=bpy.data.collections.get("R004E - spherical LED inspection markers")
if C is None or M is None: raise RuntimeError("R004E collections missing")
if rig.animation_data and (rig.animation_data.action or len(rig.animation_data.nla_tracks)):
    raise RuntimeError("Existing animation detected; preserve it before applying this checkpoint")
# Retarget the existing mechanical skeleton, no duplicate bones.
legs=["front_left","front_right","back_left","back_right"]
names=[x for leg in legs for x in ("body_to_"+leg+"_leg_b",leg+"_leg_b_to_a")]
other=["motor_8_to_tail","neck1_to_motor_9","neck2_to_motor_10","neck3_to_motor_11"]
assert all(n in rig.pose.bones for n in names+other)
assert all(rig.pose.bones[names[i+1]].parent==rig.pose.bones[names[i]] for i in range(0,8,2))
# Require a rest scene for spatial corrections.
for b in rig.pose.bones:
    if b.name!="base_link" and (b.matrix_basis.to_translation().length>1e-6 or b.matrix_basis.to_quaternion().angle>1e-4):
        raise RuntimeError("Expected zero-joint R004E at source frame; found pose on "+b.name)
bpy.context.view_layer.update()
def bounds(o):
    v=[o.matrix_world@Vector(x)*1000 for x in o.bound_box]
    return Vector([min(x[i] for x in v) for i in range(3)]),Vector([max(x[i] for x in v) for i in range(3)])
def center(o):
    lo,hi=bounds(o);return (lo+hi)/2
def singleton(n):
    o=bpy.data.objects.get(n)
    if not o: raise RuntimeError("Missing "+n)
    return o
def move(o,xyz):
    w=o.matrix_world.copy();w.translation=Vector(xyz)*.001;o.matrix_world=w
    bpy.context.view_layer.update()
def update_marker(o,xyz,why):
    move(o,xyz);o["source"]=why;o["provisional"]=True
    return {"name":o.name,"xyz_mm":[round(float(x),4) for x in xyz],"source":why}
# Owner confirmed previously selected endpoint PWM7, hence opposite endpoint PWM4.
pcb_top=bounds(singleton("PCB"))[1].z
pins=[singleton("PWM2_3_"+str(i)+"_base") for i in range(3)]
msta=(max(bounds(o)[1].x for o in pins)+1.8,sum(center(o).y for o in pins)/3,pcb_top+.4)
sw=singleton("PowerSwitch");lo,hi=bounds(sw)
adc=[singleton("ADC_"+str(i)+"_2_base") for i in range(4)]
# LED between switch and ADC, nearly touching switch; outboard pin row alignment.
pwr=(lo.x-1.9,center(sw).y,pcb_top+.4)
assert max(bounds(o)[1].x for o in adc)+1.8<pwr[0]<lo.x
changes=[]
changes.append(update_marker(next(o for o in M.objects if o["emitter_id"]=="HAT_MSTA"),msta,"owner confirmed PWM2_3 endpoint = PWM4, offset estimated"))
changes.append(update_marker(next(o for o in M.objects if o["emitter_id"]=="HAT_PWR"),pwr,"owner: switch-to-ADC line, immediately adjacent to switch; offset estimated"))
# Pi front/port edge: on the PCB top, beside the forward left standoff, red outboard.
# Preserve existing round markers, but do not leave duplicate non-round marker geometry.
def material(color):
    m=bpy.data.materials.get("R004F_"+color) or bpy.data.materials.new("R004F_"+color)
    m.diffuse_color={"red":(1,.015,.015,1),"green":(.015,1,.08,1),"sensor":(.66,.69,.65,1),"dark":(.09,.1,.11,1),"metal":(.5,.5,.5,1)}[color]
    return m
def attach(o,parent,coll):
    for c in list(o.users_collection):c.objects.unlink(o)
    coll.objects.link(o);bpy.context.view_layer.update();w=o.matrix_world.copy()
    o.parent=parent;o.parent_type="OBJECT"
    if parent==rig:o.parent_type="BONE";o.parent_bone="base_link"
    o.matrix_world=w;bpy.context.view_layer.update()
def round_marker(id,color,xyz):
    # Retire previous marker aliases even if the size or mesh differs; do not modify Pi mesh.
    retired=[]
    for o in list(s.objects):
        n=re.sub(r"\.\d{3}$","",o.name).upper()
        if n in {id,"MARK_"+id,"LED_"+id}:
            o.hide_render=True;o.hide_set(True);o.hide_viewport=True;o.name="RETIRED_R004E_"+o.name;retired.append(o.name)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,radius=.0018,location=Vector(xyz)*.001)
    o=bpy.context.object;o.name="MARK_"+id;o.data.materials.append(material(color));o.color=material(color).diffuse_color
    attach(o,rig,M);o.hide_render=True;o.show_in_front=True;o["emitter_id"]=id
    return o,retired
# PCB front edge derived from R004B + R004D registration. Owner-confirmed corner/ordering,
# exact package offsets not measured. Same x gives forward-facing LED pair.
for id,col,loc in [("PI_PWR","red",(44.25,26.5,126.0)),("PI_ACT","green",(44.25,23.1,126.0))]:
    o,retired=round_marker(id,col,loc)
    change=update_marker(o,loc,"owner: forward edge, red outboard near standoff; offset estimated")
    change["retired"]=retired;changes.append(change)

# No exact matching public CAD found. Enrich existing hole-registered envelopes with
# original primitives based on documented component arrangement, not a counterfeit CAD import.
def cube(name,xyz,dim,color,parent):
    bpy.ops.mesh.primitive_cube_add(size=1,location=Vector(xyz)*.001)
    o=bpy.context.object;o.name=name;o.dimensions=Vector(dim)*.001
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.data.materials.append(material(color));attach(o,parent,C);o["provisional"]=True;return o
sound=singleton("Sound Direction Sensor - provisional longitudinal PCB")
sound.data.materials.clear();sound.data.materials.append(material("sensor"))
sc=center(sound);surface=bounds(sound)[1].z
for i,theta in enumerate([0,2*math.pi/3,4*math.pi/3],1):
    x=sc.x+16*math.cos(theta);y=sc.y+16*math.sin(theta)
    bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=.0028,depth=.0022,location=Vector((x,y,surface+1.1))*.001)
    o=bpy.context.object;o.name=f"SOUND_MK{i} - provisional microphone envelope";o.data.materials.append(material("metal"));attach(o,sound,C);o["provisional"]=True
cube("Sound U1 - provisional controller",(sc.x,sc.y,surface+.5),(6,6,1),"dark",sound)
cube("Sound J1 - provisional 7-pin connector",(sc.x,sc.y-24,surface+1.5),(15,4,3),"sensor",sound)
imu=singleton("6-DOF IMU - provisional vertical PCB");ic=center(imu)
for tag,dx in (("J1",-7.8),("J2",7.8)):
    cube("IMU "+tag+" - provisional SH1.0 connector",(ic.x+dx,ic.y+1.6,ic.z),(3,2.2,6),"sensor",imu)

# Load numerical output from pinned SunFounder ActionDict.forward. These are actual
# SDK angle samples; Joel's upper/lower link lengths and zero geometry differ slightly.
g=json.loads(Path(args.gait).read_text())
assert g["source_commit"]=="cee4bff0874641143c1dad101a40ba88897a4c20"
assert g["order"]==legs and len(g["samples"])==49
samples=[x["servo_deg"] for x in g["samples"]]
assert all(len(row)==8 and all(math.isfinite(x) for x in row) for row in samples)
# Joel's leg bone local +Y is the published URDF hinge axis, mirrored on right.
# SDK angles already mirror the right-hand channels. At zero: upper link down,
# lower link forward, hence SDK alpha and beta-90 map to local Y directly.
for n in names:
    b=rig.pose.bones[n]
    axis=(rig.matrix_world.to_3x3()@b.bone.matrix_local.to_3x3()@Vector((0,1,0))).normalized()
    expect=1 if "left" in n else -1
    assert axis.y*expect>.99,(n,axis)
    b.rotation_mode="XYZ"
for i,n in enumerate(names):
    values=[math.radians(a[i]) for a in samples]
    limits=[c for c in rig.pose.bones[n].constraints if c.type=="LIMIT_ROTATION"]
    for c in limits:
        if c.use_limit_y and (min(values)<c.min_y-1e-6 or max(values)>c.max_y+1e-6):
            raise RuntimeError(f"SDK sample violates {n} limit; not clipping")
# The SDK appends origin, which is not identical to its first sample. Append first
# pose to the preview to explicitly close the repeated cycle.
rows=samples+[samples[0]]
fps=30;s.render.fps=fps;s.render.fps_base=1
frames=[1]
for a,b in zip(rows,rows[1:]):
    duration=max(abs(x-y) for x,y in zip(a,b))/(g["nominal_max_dps"]*args.speed/100)
    frames.append(frames[-1]+max(1,math.ceil(duration*fps)))
rig.animation_data_create();action=bpy.data.actions.new("PONY | SunFounder forward | stationary-root loop")
action.use_fake_user=True;rig.animation_data.action=action
for frame,row in zip(frames,rows):
    for n,deg in zip(names,row):
        b=rig.pose.bones[n];b.rotation_euler=(0,math.radians(deg),0);b.keyframe_insert(data_path="rotation_euler",index=1,frame=frame,group=n)
# API compatible with both legacy and layered actions, including 5.x.
def curves(action):
    if hasattr(action,"fcurves"):
        try:
            f=list(action.fcurves)
            if f:return f
        except (AttributeError,RuntimeError):pass
    return [fc for layer in action.layers for strip in layer.strips for bag in strip.channelbags for fc in bag.fcurves]
fcs=curves(action);assert len(fcs)==8,len(fcs)
for fc in fcs:
    for k in fc.keyframe_points:k.interpolation="LINEAR"
    fc.modifiers.new("CYCLES")
# Verify values at every sample and closure at first/end. Frame-range is one cycle,
# with endpoint excluded from playback to avoid duplicate first frame.
maxerr=0
for frame,row in zip(frames,rows):
    s.frame_set(frame)
    for n,deg in zip(names,row):
        maxerr=max(maxerr,abs(rig.pose.bones[n].rotation_euler.y-math.radians(deg)))
assert maxerr<1e-5,maxerr
s.frame_start=frames[0];s.frame_end=frames[-1]-1;s.frame_set(frames[0])
rig.show_in_front=True;rig.data.display_type="OCTAHEDRAL"
# Leave the rig selected for Pose Mode inspection; don't obstruct solid viewport with bones.
bpy.ops.object.select_all(action="DESELECT")
rig.select_set(True);bpy.context.view_layer.objects.active=rig
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=="VIEW_3D":
            area.spaces.active.overlay.show_overlays=False
receipt={"revision":"R004F","source":src.name,"LED_corrections":changes,
         "sensor_CAD":"No verified matching public CAD found. Original provisional envelopes and documented component layout only.",
         "SDK_revision":g["source_commit"],"SDK_samples":len(samples),"keys_per_channel":len(rows),
         "bones":names+other,"animated_bones":names,"head_tail":"neutral; 4 existing actuator bones retained",
         "fps":fps,"default_speed_percent":args.speed,"cycle_frames":frames[-1]-frames[0],
         "cycle_s":(frames[-1]-frames[0])/fps,"max_key_error_rad":maxerr,
         "timing":"Preview estimated from nominal 428 dps and API speed, quantized up to nearest frame; not measured hardware timing",
         "root":"stationary; no physics, ground-contact or root-motion validation",
         "mapping":"SDK channels mirrored by SDK; Joel local Y hinge axes verified; no additional servo-zero offset, physical fit provisional"}
out.parent.mkdir(parents=True,exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=str(out));out.with_suffix(".json").write_text(json.dumps(receipt,indent=2)+"\n")
print(f"PASS R004F: {len(names)} animated + {len(other)} retained actuator bones; 49 SDK samples; loop {receipt['cycle_s']:.3f} seconds; max key error {maxerr:.3g} rad")
