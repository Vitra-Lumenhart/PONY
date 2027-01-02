"""R040 overlay on the existing R004G animated PONY file; never builds a new rig."""
import argparse,json,math,sys
from pathlib import Path
import bpy
import numpy as np
from mathutils import Vector

IDS=dict(zip(("HAT_BAT1","HAT_BAT2","HAT_MSTA","HAT_PWR","PI_PWR","SOUND_R","SOUND_G","IMU_PWR"),
             ("amber","amber","amber","green","red","red","green","red")))
RGB={"red":(1,.025,.01,1),"amber":(1,.48,.015,1),"green":(.02,1,.08,1)}
COL="R040 · optical rays"

def checked_camera(c):
    R=np.asarray(c["R_world_to_camera"],float); origin=np.asarray(c["center_m"],float)
    vals=np.asarray([c[k] for k in ("fx","fy","cx","cy")],float)
    D=np.asarray(c["distortion"],float)
    if R.shape!=(3,3) or origin.shape!=(3,) or D.shape!=(5,) or not np.all(np.isfinite(np.r_[R.ravel(),origin,vals,D])):
        raise ValueError("invalid camera parameters")
    if not np.allclose(R@R.T,np.eye(3),atol=1e-5) or abs(np.linalg.det(R)-1)>1e-5 or min(vals[:2])<=0:
        raise ValueError("invalid camera rotation or focal length")
    return R,origin,vals,D

def distort(x,y,D):
    k1,k2,p1,p2,k3=D;r=x*x+y*y
    d=1+k1*r+k2*r*r+k3*r*r*r
    return np.array([x*d+2*p1*x*y+p2*(r+2*x*x),y*d+p1*(r+2*y*y)+2*p2*x*y])

def ray(c,u,v):
    R,origin,K,D=checked_camera(c)
    target=np.array([(u-K[2])/K[0],(v-K[3])/K[1]])
    xy=target.copy()
    for _ in range(30):
        error=distort(*xy,D)-target
        if np.linalg.norm(error)<1e-10:break
        eps=1e-6
        J=np.column_stack([(distort(*(xy+np.eye(2)[i]*eps),D)-distort(*xy,D))/eps for i in range(2)])
        xy-=np.linalg.solve(J,error)
    if not np.all(np.isfinite(xy)) or np.linalg.norm(distort(*xy,D)-target)>1e-7:
        raise ValueError("distortion inversion failed")
    vec=R.T@np.r_[xy,1.]
    return origin,vec/np.linalg.norm(vec)

def closest_ray(a,d,b,e):
    # Closest points on two forward rays; reject degenerate/behind-camera results.
    M=np.column_stack((d,-e))
    if np.linalg.norm(np.cross(d,e))<.03:return None
    t=np.linalg.lstsq(M,b-a,rcond=None)[0]
    if min(t)<=0:return None
    p=a+t[0]*d;q=b+t[1]*e
    return (p+q)/2,float(np.linalg.norm(p-q))

def marker_objects(scene):
    out={}
    for name in IDS:
        found=[o for o in scene.objects if not o.hide_viewport and
               (o.get("emitter_id")==name or o.name=="MARK_"+name)]
        if len(found)!=1:raise ValueError(f"expected one active R004G marker {name}, got {len(found)}")
        out[name]=found[0]
    return out

def signature(rig):
    a=rig.animation_data.action
    try:f=list(a.fcurves)
    except (AttributeError,RuntimeError):f=[]
    if not f:f=[x for l in a.layers for st in l.strips for bag in st.channelbags for x in bag.fcurves]
    return (a.name,[(c.data_path,c.array_index,[(tuple(k.co),k.interpolation) for k in c.keyframe_points],
                    tuple(m.type for m in c.modifiers)) for c in f])

def material(color):
    m=bpy.data.materials.new("R040 beam "+color);m.diffuse_color=RGB[color]
    m.use_nodes=True;n=m.node_tree.nodes;n.clear()
    em=n.new("ShaderNodeEmission");em.inputs["Color"].default_value=RGB[color];em.inputs["Strength"].default_value=4
    out=n.new("ShaderNodeOutputMaterial");m.node_tree.links.new(em.outputs[0],out.inputs["Surface"])
    return m

def line(collection,mat,name,coords,radius):
    data=bpy.data.curves.new(name,"CURVE");data.dimensions="3D";data.bevel_depth=radius;data.bevel_resolution=1
    sp=data.splines.new("POLY");sp.points.add(len(coords)-1)
    for p,co in zip(sp.points,coords):p.co=(*co,1)
    ob=bpy.data.objects.new(name,data);collection.objects.link(ob);data.materials.append(mat)
    ob.show_in_front=True;return ob

def keyline(ob,a,b,frame):
    for i,co in enumerate((a,b)):
        p=ob.data.splines[0].points[i];p.co=(*co,1)
        p.keyframe_insert(data_path="co",frame=frame)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--demo",action="store_true",help="synthetic rays to actual existing animated markers")
    p.add_argument("--maps",type=Path);p.add_argument("--rig",type=Path)
    p.add_argument("--max-range-m",type=float,default=5)
    p.add_argument("--model-frame",type=int,help="explicitly registered pose frame for measured rays")
    a=p.parse_args(sys.argv[sys.argv.index("--")+1:])
    src=Path(bpy.data.filepath).resolve();out=a.output.resolve()
    if not src.is_file() or out==src or out.exists() or out.with_suffix(".json").exists():
        raise ValueError("open existing animated blend and choose an unused output")
    if not 0<a.max_range_m<=30:raise ValueError("invalid ray length")
    s=bpy.context.scene
    rigs=[o for o in s.objects if o.type=="ARMATURE" and "base_link" in o.pose.bones and o.animation_data and o.animation_data.action]
    if len(rigs)!=1:raise ValueError("expected existing animated base_link rig")
    rig=rigs[0];sig=signature(rig);oldframe=s.frame_current
    if not sig[1]:raise ValueError("rig has no animation channels")
    marker=marker_objects(s);scale=float(s.unit_settings.scale_length)
    if scale<=0:raise ValueError("invalid scene units")
    if bpy.data.collections.get(COL):raise ValueError("R040 overlay already present; use original model")
    if not a.demo and (not a.maps or not a.rig or a.model_frame is None):
        raise ValueError("measured mode requires --maps, --rig and registered --model-frame")
    if a.demo and (a.maps or a.rig):raise ValueError("demo and live data are separate")
    collection=bpy.data.collections.new(COL);s.collection.children.link(collection)
    materials={c:material(c) for c in RGB}
    receipt=dict(schema="pony.blender.r040.v1",mode="synthetic_demo" if a.demo else "measured",
        model=src.name,animation_action=sig[0],existing_channels=len(sig[1]),
        verified_world_intersections=False,observations=[],unregistered_maps=[])
    def positions():
        bpy.context.view_layer.update()
        dg=bpy.context.evaluated_depsgraph_get()
        return {n:np.array(o.evaluated_get(dg).matrix_world.translation)*scale for n,o in marker.items()}
    if a.demo:
        # Synthetic geometry is explicitly not physical measurement: beams
        # intentionally point to model markers, with fixed camera origins.
        points=positions();center=np.mean(list(points.values()),axis=0)
        origins=[center+np.array([.85,-.65,.5]),center+np.array([-.7,.8,.45])]
        beams={(i,n):line(collection,materials[c],f"DEMO {i+1} → {n}",
                          (origin/scale,points[n]/scale),.0007/scale)
               for i,origin in enumerate(origins) for n,c in IDS.items()}
        frames=list(range(s.frame_start,s.frame_end+1))
        if len(frames)>1000:raise ValueError("demo timeline exceeds 1000 frames")
        for f in frames:
            s.frame_set(f);points=positions()
            for (i,n),ob in beams.items():keyline(ob,origins[i]/scale,points[n]/scale,f)
        receipt.update(demo_frames=len(frames),synthetic_camera_centers_m=[x.tolist() for x in origins])
    else:
        data=json.loads(a.maps.read_text());cal=json.loads(a.rig.read_text())
        if data["schema"]!="pony.cloarks.ledmap_bundle.v1" or cal.get("registration_verified") is not True:
            raise ValueError("requires registered R005-compatible per-sequence rig data")
        # Each pose is tied to the exact decoder run and sequence. A sweep
        # cannot reuse a static extrinsic indiscriminately.
        pose={}
        for c in cal["cameras"]:
            key=(c["name"],c["source_run"],c["seq"])
            if key in pose:raise ValueError("duplicate registered pose")
            checked_camera(c);pose[key]=c
        s.frame_set(a.model_frame);points=positions()
        qualified=[]
        for dataset in data["datasets"]:
            for m in dataset["maps"]:
                key=(m["camera"],m.get("source_run"),m["seq"])
                c=pose.get(key)
                if c is None or c.get("model_frame")!=a.model_frame:
                    receipt["unregistered_maps"].append(list(key));continue
                if (m["native_width"],m["native_height"])!=(c["width"],c["height"]):raise ValueError("resolution mismatch")
                for i,p in enumerate(m["peaks"]):
                    color=p["color"];u,v=p["x"],p["y"]
                    if color not in RGB or not (0<=u<c["width"] and 0<=v<c["height"]):continue
                    o,d=ray(c,u,v)
                    end=o+d*a.max_range_m
                    label=f'{m["camera"]} {m["seq"]} {color} {i}'
                    line(collection,materials[color],label,(o/scale,end/scale),.0008/scale)
                    theta=math.radians(p["angle_deg"])
                    for radius,angle in ((p["three_sigma_major_radius_px"],theta),(p["three_sigma_minor_radius_px"],theta+math.pi/2)):
                        for sign in (-1,1):
                            _,edge=ray(c,u+sign*radius*math.cos(angle),v+sign*radius*math.sin(angle))
                            line(collection,materials[color],label+" 3σ edge",(o/scale,(o+edge*a.max_range_m)/scale),.00018/scale)
                    miss={n:float(np.linalg.norm(q-o-max(0,np.dot(q-o,d))*d)) for n,q in points.items() if IDS[n]==color}
                    row=dict(camera=m["camera"],source_run=m.get("source_run"),seq=m["seq"],peak_index=i,color=color,
                             candidate_model_miss_m=miss,identity_verified=False)
                    receipt["observations"].append(row)
                    qualified.append((m,p,o,d))
        if not qualified:raise ValueError("no registered measured Gaussian peaks; no fabricated world rays")
        # Exploratory same-color intersections only with explicit shared clock
        # and measured time-match evidence. No assertion that IDs match.
        receipt["crossing_candidates"]=[]
        for i,(m,p,o,d) in enumerate(qualified):
            for n,q,b,e in qualified[i+1:]:
                if m["camera"]==n["camera"] or p["color"]!=q["color"]:continue
                c1=pose[(m["camera"],m.get("source_run"),m["seq"])]
                c2=pose[(n["camera"],n.get("source_run"),n["seq"])]
                t1=c1.get("acquisition_time_s");t2=c2.get("acquisition_time_s")
                if not c1.get("clock_id") or c1.get("clock_id")!=c2.get("clock_id") or t1 is None or t2 is None or abs(t1-t2)>.05:continue
                x=closest_ray(o,d,b,e)
                if x and x[1]<.025:
                    receipt["crossing_candidates"].append(dict(color=p["color"],midpoint_m=x[0].tolist(),ray_gap_m=x[1],
                      identity_verified=False,sequences=[m["seq"],n["seq"]]))
    s.frame_set(oldframe)
    if signature(rig)!=sig:raise RuntimeError("original rig animation changed")
    receipt["animation_preserved"]=True
    out.parent.mkdir(parents=True,exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(out))
    out.with_suffix(".json").write_text(json.dumps(receipt,indent=2,allow_nan=False)+"\n")
    print("R040 OVERLAY PASS",receipt["mode"],len(collection.objects),"rays; existing animation preserved")

if __name__=="__main__":main()
