"""PONY R004E: marker-only retrofit of the locally inspected R004D scene.
Run in Blender, not stock Python. No external network or hardware access.
"""
import bpy
import argparse, json, re, sys
from pathlib import Path
from mathutils import Vector

ap = argparse.ArgumentParser()
ap.add_argument("--output", required=True)
ap.add_argument("--pwm4", choices=["PWM2_0", "PWM2_3"], default="PWM2_0",
                help="Select numbered PWM4 endpoint of middle bank; default is model naming hypothesis")
args = ap.parse_args(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else [])
scene = bpy.context.scene
src = Path(bpy.data.filepath).resolve()
out = Path(args.output).resolve()
if src == out or out.exists():
    raise SystemExit("Refusing to overwrite an existing blend file")
if not src.name.endswith("R004D.blend"):
    raise SystemExit("Expected an inspected R004D.blend input")
rig = next((o for o in scene.objects if o.type=="ARMATURE" and "base_link" in o.pose.bones), None)
if not rig:
    raise RuntimeError("base_link armature missing")
pi = bpy.data.collections.get("05 - Raspberry Pi 4B")
hat = bpy.data.collections.get("06 - Robot HAT V5")
if not pi or not hat:
    raise RuntimeError("Expected R004D Pi and HAT collections are absent")
if bpy.data.collections.get("R004E - electronics"):
    raise RuntimeError("R004E collection already exists")

def bounds(o):
    v = [o.matrix_world @ Vector(p) * 1000 for p in o.bound_box]
    return Vector([min(p[i] for p in v) for i in range(3)]), Vector([max(p[i] for p in v) for i in range(3)])
def named(n):
    o = bpy.data.objects.get(n)
    if not o or o not in hat.all_objects[:]:
        raise RuntimeError("Missing HAT source mesh: "+n)
    return o
def center(o):
    a,b=bounds(o); return (a+b)/2
def collection_bounds(c):
    bb=[bounds(o) for o in c.all_objects if o.type=="MESH" and not re.search(r"LED|MARK",o.name,re.I)]
    return Vector([min(a[i] for a,b in bb) for i in range(3)]), Vector([max(b[i] for a,b in bb) for i in range(3)])

bpy.context.view_layer.update()
pl,ph=collection_bounds(pi)
hl,hh=bounds(named("PCB"))
# R004D geometry receipt: verified coordinate frame, not physical calibration.
# Validate the source rather than silently applying these coordinates to an unrelated scene.
assert abs(pl.x+43.207)<1.0 and abs(hl.z-145.55)<1.0, (tuple(pl),tuple(hl))
pcb_top=hh.z
aft=-16.707; fore=41.293; port=24.4545; starboard=-24.5455
# Rear connector shell is the 21.2 x 15.6 x 13.5 mm RJ45, not either USB shell.
# Derived from R004B connected-component AABB, after R004D (+.283,+1.2045,+13.25) mm.
jack_lo=Vector((-43.207,-25.5955,125.55))
jack_hi=Vector((-22.007,-9.9955,139.05))
# Capture old marker locations before replacing. Hide legacy stand-alone square markers
# and balls, never cut unknown vertices out of the Pi mesh.
retire=[]
ids={"HAT_USR","HAT_BAT1","HAT_BAT2","HAT_CHG","HAT_PWR","HAT_MSTA","MSTA_CANDIDATE","MSTA",
     "PI_ETH_G","PI_ETH_Y","PI_ETH_LINK","PI_ETH_ACT","GYRO_PWR","IMU_PWR","SOUND_G","SOUND_R"}
for o in list(scene.objects):
    if o.type != "MESH": continue
    n=re.sub(r"\.\d{3}$","",o.name).upper()
    canonical=re.sub(r"^(MARK_|LED_)","",n)
    a,b=bounds(o); p=(a+b)/2; size=b-a
    # Legacy separate squares are on/near the RJ45 top face. Require marker/LED semantics
    # or a small red/amber/green material, and exclude board/HAT objects by height.
    def chromatic(c):
        r,g,b=c[:3]
        return max(r,g,b)>.4 and b<.4 and (r>g*1.2 or g>r*1.2 or r>.5 and g>.2)
    colored=chromatic(o.color) or any(m and chromatic(m.diffuse_color) for m in o.data.materials)
    top_jack=(max(size)<5 and abs(p.x-jack_lo.x)<3 and jack_lo.y-2<p.y<jack_hi.y+2
              and abs(p.z-jack_hi.z)<3 and (colored or re.search(r"ETH|LED|MARK",n)))
    if canonical in ids or top_jack:
        # Physical source HAT mesh components have names User_LED etc, intentionally untouched.
        retire.append(o)
for o in retire:
    o.hide_render=True; o.hide_set(True); o.hide_viewport=True
    o.name="RETIRED_R004D_"+o.name

C=bpy.data.collections.new("R004E - electronics")
scene.collection.children.link(C)
M=bpy.data.collections.new("R004E - spherical LED inspection markers"); C.children.link(M)
colors={"red":(1,.015,.015,1),"amber":(1,.48,.015,1),"green":(.015,1,.08,1),
        "pcb":(.04,.21,.12,1),"imu":(.64,.69,.63,1),"chip":(.035,.035,.035,1)}
receipt={"revision":"R004E","source":src.name,"axes":"+X forward, +Y port, +Z up; mm",
         "geometry":"provisional sensor reconstruction; marker positions not physical metrology",
         "retired":[o.name for o in retire],"emitters":[],"pwm4_candidate":args.pwm4}

def attach(o,coll,parent=None):
    for c in list(o.users_collection): c.objects.unlink(o)
    coll.objects.link(o)
    bpy.context.view_layer.update()
    w=o.matrix_world.copy()
    o.parent=parent or rig
    if parent is None:
        o.parent_type="BONE"; o.parent_bone="base_link"
    o.matrix_world=w
    bpy.context.view_layer.update()
def mat(o,c):
    m=bpy.data.materials.get("R004E_"+c) or bpy.data.materials.new("R004E_"+c)
    m.diffuse_color=colors[c]; o.data.materials.clear();o.data.materials.append(m)
    o.color=colors[c]
def cube(name,p,d,c,parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=Vector(p)*.001)
    o=bpy.context.object;o.name=name;o.dimensions=Vector(d)*.001
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    mat(o,c);attach(o,C,parent);return o
def marker(name,color,p,parent=None,source="",provisional=True):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,radius=.0018,location=Vector(p)*.001)
    o=bpy.context.object;o.name="MARK_"+name;mat(o,color);attach(o,M,parent)
    o.show_in_front=True;o.hide_render=True
    o["source"]=source;o["provisional"]=provisional;o["emitter_id"]=name
    receipt["emitters"].append({"id":name,"color":color,"xyz_mm":[round(float(x),4) for x in p],
                                "source":source,"provisional":provisional})
    return o
def bore(board,p,rotation=(0,0,0),radius=2.65):
    bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=radius*.001,depth=.006,location=Vector(p)*.001,rotation=rotation)
    cutter=bpy.context.object
    bpy.context.view_layer.objects.active=board
    mod=board.modifiers.new("Mounting hole","BOOLEAN");mod.operation="DIFFERENCE";mod.object=cutter
    bpy.ops.object.modifier_apply(modifier=mod.name)
    bpy.data.objects.remove(cutter,do_unlink=True)

# Sound PCB: long axis fore/aft, narrow edge at aft mounting pair, 3 mm hole-to-edge allowance.
# 1.6 mm PCB above the retained plate (top 115.95 mm), below the Pi.
sound_z=116.75
sound=cube("Sound Direction Sensor - provisional longitudinal PCB",
           ((aft+fore)/2,(port+starboard)/2,sound_z),(fore-aft+6,port-starboard+6,1.6),"pcb")
for x in (aft,fore):
    for y in (port,starboard): bore(sound,(x,y,sound_z))
sound["provisional"]=True
# Inboard offset: 4.8 mm clears the 2.5 mm standoff plus 1.8 mm sphere.
marker("SOUND_G","green",(aft,port-4.8,sound_z+1.05),sound,"owner observation: port aft standoff; offset estimated")
marker("SOUND_R","red",(aft,starboard+4.8,sound_z+1.05),sound,"owner observation: starboard aft standoff; offset estimated")
receipt["sound_board"]={"bounds_mm":[aft-3,fore+3,starboard-3,port+3],"width_mm":55,"length_mm":64,
                        "aft_edge_to_jack_mm":round(aft-3-jack_lo.x,3),"LED_inboard_offset_mm":4.8}

# Mark four existing HAT model packages, preserving their mesh geometry.
for name,color,source in [("HAT_USR","green","User_LED"),("HAT_BAT1","amber","Battery_LED_1"),
                         ("HAT_BAT2","amber","Battery_LED_2"),("HAT_CHG","red","Charge_LED")]:
    obj=named(source); p=center(obj);p.z=bounds(obj)[1].z
    marker(name,color,p,obj,source+" model package; spectrum/location still subject to real-board verification")
# PWM pin 4: middle bank endpoint, MCU/inboard side of the three-pin row.
pins=[named(args.pwm4+"_"+str(i)+"_base") for i in range(3)]
px=max(bounds(p)[1].x for p in pins)+1.8
py=sum(center(p).y for p in pins)/3
marker("HAT_MSTA","amber",(px,py,pcb_top+.4),None,"owner: next to PWM4; selected endpoint and offset provisional")
sw=named("PowerSwitch"); p=center(sw)
marker("HAT_PWR","green",(p.x,p.y-3.3,pcb_top+.4),None,"documented PWR; provisional inboard of switch, actual offset unmeasured")

# Two round markers on the bottom edge of the rear-facing RJ45. No duplicate square
# inspection geometry. Inboard amber and outboard green match the old window ordering.
for name,color,y in [("PI_ETH_Y","amber",jack_hi.y-1.8),("PI_ETH_G","green",jack_lo.y+1.8)]:
    marker(name,color,(jack_lo.x-.1,y,jack_lo.z+1.3),None,"RJ45 shell AABB + owner: bottom of jack; offsets estimated")
    assert jack_lo.y<y<jack_hi.y
receipt["RJ45_AABB_mm"]=[list(jack_lo),list(jack_hi)]

# Restore a vertical side daughterboard from prior R004D candidate location; not an
# authoritative CAD reconstruction. The published SH3001 module has four corner holes.
imu=cube("6-DOF IMU - provisional vertical PCB",(15,35,90),(20,1.6,20),"imu")
from math import pi as PI
for x in (7.5,22.5):
    for z in (82.5,97.5): bore(imu,(x,35,z),(PI/2,0,0),1.1)
cube("IMU_SH3001 envelope",(15,36.15,90),(3.5,.7,3.5),"chip",imu)
marker("IMU_PWR","red",(15,36.1,94),imu,"prior R004D side candidate; board pose and color provisional")
imu["provisional"]=True
receipt["IMU"]="prior side location, 20x20x1.6 mm envelope, +Y facing; dimensions/pose not measured"

# Keep existing Pi onboard PWR/ACT and all eleven chest balls; never add a render light.
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=="VIEW_3D":
            area.spaces.active.shading.type="SOLID"
            area.spaces.active.shading.color_type="MATERIAL"
            area.spaces.active.overlay.show_overlays=False
bpy.ops.object.select_all(action="DESELECT")
assert len(receipt["emitters"])==11
assert len(set(e["id"] for e in receipt["emitters"]))==11
assert all(o.hide_render and o.type=="MESH" for o in M.objects)
bpy.context.view_layer.update()
for e in receipt["emitters"]:
    o=next(o for o in M.objects if o["emitter_id"]==e["id"])
    actual=o.matrix_world.translation*1000
    assert (actual-Vector(e["xyz_mm"])).length<.02,(e["id"],actual,e["xyz_mm"])
out.parent.mkdir(parents=True,exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=str(out))
out.with_suffix(".json").write_text(json.dumps(receipt,indent=2)+"\n")
print("PASS: R004E saved",out,"; retired",len(retire),"legacy objects; markers",len(receipt["emitters"]))
