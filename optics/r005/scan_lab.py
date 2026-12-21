"""PONY R005A: actual R004G geometry, fixed-camera 4pi temporal landmark atlas.
Executed in Blender; no hardware, networking, render lamps, or writes to source scene.
"""
import argparse,json,math,sys,time,hashlib
from pathlib import Path
import bpy,numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
sys.path.insert(0,str(Path(__file__).resolve().parent))
from camera_model import look_at,intrinsic,project,fibonacci_sphere
p=argparse.ArgumentParser()
p.add_argument('--output',required=True)
p.add_argument('--actions',default=str(Path(__file__).with_name('lab_actions.json')))
p.add_argument('--views',type=int,default=4096)
p.add_argument('--distance-m',type=float,default=1.25)
p.add_argument('--width',type=int,default=2304);p.add_argument('--height',type=int,default=1296)
p.add_argument('--fps',type=float,default=15);p.add_argument('--hfov',type=float,default=80)
p.add_argument('--calibration',help='JSON: width,height,fx,fy,cx,cy,distortion [k1,k2,p1,p2,k3], optional fps')
p.add_argument('--rig',help='optional fixed-camera replacement for sphere; JSON camera list, each with name, center_m, R_world_to_camera, camera intrinsics')
p.add_argument('--profile',choices=['normal','usb','panel','all'],default='all')
p.add_argument('--speed',type=float,default=50)
p.add_argument('--preview-views',type=int,default=128)
p.add_argument('--limit-frames',type=int,default=0,help='TEST ONLY: cut each action to first N frames')
args=p.parse_args(sys.argv[sys.argv.index('--')+1:])
src=Path(bpy.data.filepath).resolve();out=Path(args.output).resolve()
if not src.name.endswith('R004G.blend') or out.exists():raise RuntimeError('Use R004G and a new output directory')
if args.distance_m<=.25 or not (5<args.hfov<175) or not 0<args.speed<=100 or args.fps<=0:raise ValueError('invalid optics/speed')
out.mkdir(parents=True)
s=bpy.context.scene;rig=next(o for o in s.objects if o.type=='ARMATURE' and 'base_link' in o.pose.bones)
# Clear action in memory only; never save the scene. Programmatically pose at exact SDK samples.
rig.animation_data_clear()
for b in rig.pose.bones:b.matrix_basis.identity()
bpy.context.view_layer.update()
legs=['front_left','front_right','back_left','back_right']
names=[n for leg in legs for n in ('body_to_'+leg+'_leg_b',leg+'_leg_b_to_a')]
assert all(n in rig.pose.bones for n in names)
for n in names:rig.pose.bones[n].rotation_mode='XYZ'
# Fixed toe anchors: average farthest-forward 3mm of the lower leg mesh in zero pose.
# Anchor is a repeatable geometric proxy, not a characterized sole contact point.
toes=[]
for leg in legs:
    o=next(o for o in s.objects if o.type=='MESH' and o.name.startswith(leg+'_leg_a |'))
    world=np.array([tuple(o.matrix_world@v.co) for v in o.data.vertices])
    subset=world[:,0]>=world[:,0].max()-.003
    zcut=np.quantile(world[subset,2],.30)
    ix=np.where(subset & (world[:,2]<=zcut+1e-7))[0]
    assert len(ix)
    local=sum((o.data.vertices[int(i)].co for i in ix),Vector())/len(ix)
    toes.append((o,local))

# Owner-observed normal operating profile. Conditional sources captured separately.
normal_ids=['HAT_BAT1','HAT_BAT2','HAT_MSTA','HAT_PWR','PI_PWR','SOUND_R','SOUND_G','IMU_PWR']
colors=['amber','amber','amber','green','red','red','green','red']
normals=[(0,0,1)]*4+[(1,0,0),(0,0,1),(0,0,1),(0,1,0)]
specs=[(id,c,n,'normal') for id,c,n in zip(normal_ids,colors,normals)]
if args.profile in ('usb','all'):specs.append(('HAT_CHG','red',(0,0,1),'usb_only'))
if args.profile in ('panel','all'):
    specs += [(f'RGB_{i:02}','rgb',(1,0,0),'panel_optional') for i in range(11)]
markers=[]
for id,c,n,state in specs:
    candidates=[o for o in s.objects if o.type=='MESH' and not o.hide_viewport and not o.hide_get() and
                (o.get('emitter_id')==id or o.name=='MARK_'+id)]
    if len(candidates)!=1:raise RuntimeError(f'Expected one active {id}, found {[o.name for o in candidates]}')
    markers.append(candidates[0])
# Exclude all optical markers, retired objects, stage/preview geometry; include physical LED packages.
# Source model has no lab floor. Under-sphere views mathematical, not floor-obstructed.
physical=[]
for o in s.objects:
    if o.type!='MESH' or o.hide_viewport or o.hide_get() or o.hide_render:continue
    if o.get('emitter_id') or o.name.startswith(('MARK_','RETIRED_','LED_')):continue
    if any(any(t in c.name.lower() for t in ('presentation','emitter hypotheses','inspection markers','led markers')) for c in o.users_collection):continue
    physical.append(o)
assert len(physical)>10
# Camera centers and frames are fixed in lab, NOT tracking body. Sphere centered on initial torso.
target=np.array([0,0,.11])
def cam_params(d):
    w,h=int(d['width']),int(d['height'])
    k=np.array([d[x] for x in ('fx','fy','cx','cy')],float)
    dist=np.array(d.get('distortion',[0]*5),float)
    if not (w>0 and h>0 and k[0]>0 and k[1]>0 and len(dist)==5):raise ValueError('bad camera model')
    return w,h,k,dist
if args.calibration:
    cal=json.loads(Path(args.calibration).read_text());args.fps=float(cal.get('fps',args.fps))
    status='supplied camera intrinsics (calibration quality owner responsibility)'
else:
    fx,fy,cx,cy=intrinsic(args.width,args.height,args.hfov)
    cal=dict(width=args.width,height=args.height,fx=fx,fy=fy,cx=cx,cy=cy,distortion=[0]*5)
    status='provisional: recovered CA42-01 candidate stream size, assumed HFOV, zero distortion'
if args.rig:
    rc=json.loads(Path(args.rig).read_text())['cameras'];assert len(rc)>=2
    C=np.array([a['center_m'] for a in rc],float);R=np.array([a['R_world_to_camera'] for a in rc],float)
    cam_names=[a['name'] for a in rc]
    params=[cam_params(a) for a in rc];dirs=(C-target)/np.linalg.norm(C-target,axis=1,keepdims=True)
    status='supplied fixed-camera rig; independently calibrated extrinsics/intrinsics required'
    mode='fixed_rig'
else:
    dirs=fibonacci_sphere(args.views);C=target+args.distance_m*dirs;R=np.array([look_at(c,target) for c in C])
    cam_names=[f'V{i:04}' for i in range(len(C))]
    params=[cam_params(cal)]*len(C);mode='full_sphere'
assert np.max(np.abs(R@np.transpose(R,(0,2,1))-np.eye(3)))<1e-5 and np.all(np.linalg.det(R)>.999)
W,H,K,D=([a[i] for a in params] for i in range(4));W,H,K,D=map(np.asarray,(W,H,K,D))
V=len(C);E=len(specs)
camera_manifest=[dict(name=n,center_m=c.tolist(),R_world_to_camera=r.tolist(),width=int(w),height=int(h),K=k.tolist(),distortion=d.tolist(),
                      az_deg=float(np.degrees(np.arctan2(v[1],v[0]))),el_deg=float(np.degrees(np.arcsin(v[2]))))
                 for n,c,r,w,h,k,d,v in zip(cam_names,C,R,W,H,K,D,dirs)]
# Pure SDK numeric angle samples; timing quantized to R004F 30 fps rule.
data=json.loads(Path(args.actions).read_text())
assert data['source_commit']=='cee4bff0874641143c1dad101a40ba88897a4c20' and data['order']==legs
def samples(name):
    d=data['actions'][name]['samples'];a=np.array([x['servo_deg'] for x in d],float)
    stance=np.array([[abs(c[1]-80)<1e-6 for c in x['coords_sdk_mm']] if 'coords_sdk_mm' in x else [True]*4 for x in d])
    a=np.concatenate((a,a[:1]));stance=np.concatenate((stance,stance[:1]))
    # Clip only source push-up +/-90 to Joel +/-1.57; explicitly expose count.
    rad=np.radians(a);clip=np.clip(rad,-1.57,1.57)
    clipped=int(np.count_nonzero(np.abs(rad-clip)>1e-8))
    if np.max(np.abs(rad-clip))>math.radians(.1):raise RuntimeError('significant joint-limit mismatch')
    rate=data['nominal_max_dps']*args.speed/100
    seg=np.maximum(1,np.ceil(np.max(np.abs(np.diff(a,axis=0)),axis=1)/rate*30))/30.
    times=np.r_[0,np.cumsum(seg)];ts=np.arange(0,times[-1]+1e-9,1/args.fps)
    if len(ts)<2:raise RuntimeError('insufficient temporal samples')
    keys=np.stack([np.interp(ts,times,clip[:,j]) for j in range(8)],axis=1)
    st=stance[np.clip(np.searchsorted(times,ts,side='right')-1,0,len(stance)-1)]
    if args.limit_frames:ts,keys,st=ts[:args.limit_frames],keys[:args.limit_frames],st[:args.limit_frames]
    return ts,keys,st,clipped,float(times[-1])
def pose(angles):
    for n,a in zip(names,angles):rig.pose.bones[n].rotation_euler=(0,float(a),0)
    bpy.context.view_layer.update()
    return np.array([tuple(o.matrix_world@loc) for o,loc in toes])
def rz(t):
    c,s=math.cos(t),math.sin(t);return np.array([[c,-s,0],[s,c,0],[0,0,1.]])
def ry(t):
    c,s=math.cos(t),math.sin(t);return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def root_transform(name,feet,stance,prev,last_st,prev_R,prev_t,first):
    ids=np.flatnonzero(stance)
    if not len(ids):ids=np.arange(4)
    if name=='push_up':
        f,h=feet[:2].mean(axis=0),feet[2:].mean(axis=0)
        pitch=math.atan2(float(f[2]-h[2]),float(f[0]-h[0]))
        Q=ry(pitch);trans=np.zeros(3)
        trans[0]=first[0]-(feet@Q.T).mean(axis=0)[0]
        trans[2]=-float(np.median((feet@Q.T)[ids,2]))
    else:
        Q=prev_R.copy();trans=prev_t.copy()
        if prev is not None:
            common=np.flatnonzero(stance & last_st)
            if len(common):
                P=feet[common,:2];T=prev[common,:2]
                if name=='turn_left' and len(common)>=2:
                    P0=P-P.mean(axis=0);T0=T-T.mean(axis=0)
                    u,_,vt=np.linalg.svd(P0.T@T0)
                    A=vt.T@u.T
                    if np.linalg.det(A)<0:vt[-1,:]*=-1;A=vt.T@u.T
                    Q[:2,:2]=A
                # Forward constrained to stage x; turn allows planar movement.
                shift=np.median(T-(feet[common]@Q.T)[:,:2],axis=0)
                trans[:2]=shift
                if name=='forward':trans[1]=0
        trans[2]=-float(np.median((feet@Q.T)[ids,2]))
    return Q,trans
def mesh_bvh(Q,t):
    """World-space evaluated robot mesh, rigidly moved with estimated torso transform."""
    dg=bpy.context.evaluated_depsgraph_get()
    verts=[];polys=[]
    for o in physical:
        ev=o.evaluated_get(dg);m=ev.to_mesh()
        try:
            m.calc_loop_triangles();start=len(verts)
            a=np.empty(len(m.vertices)*3,dtype=np.float32);m.vertices.foreach_get('co',a)
            a=a.reshape(-1,3);mw=np.array(ev.matrix_world,dtype=float)
            a=((a@mw[:3,:3].T+mw[:3,3])@Q.T+t)
            verts.extend(map(tuple,a))
            polys.extend(tuple(start+int(i) for i in tri.vertices) for tri in m.loop_triangles)
        finally:ev.to_mesh_clear()
    return BVHTree.FromPolygons(verts,polys,all_triangles=True)
def observations(points,norm,bvh):
    uv,z=project(points,C,R,K,D)
    inframe=(z>0)&np.isfinite(uv).all(axis=-1)&(uv[:,:,0]>=0)&(uv[:,:,0]<W[:,None])&(uv[:,:,1]>=0)&(uv[:,:,1]<H[:,None])
    d=C[:,None,:]-points[None,:,:];dist=np.linalg.norm(d,axis=2)
    dirs_to_camera=d/dist[:,:,None]
    cosine=np.einsum('vej,ej->ve',dirs_to_camera,norm)
    facing=cosine>0
    flags=inframe.astype(np.uint8)|(facing.astype(np.uint8)<<1)
    # Ray from camera toward optical center. Endpoint tolerance 0.7mm prevents
    # self-occlusion by small physical package. Markers not in BVH.
    for j in range(E):
        dest=points[j]
        for i in np.flatnonzero(inframe[:,j]&facing[:,j]):
            hit=bvh.ray_cast(Vector(C[i]),Vector(-dirs_to_camera[i,j]),max(0,float(dist[i,j]-.0007)))[0]
            if hit is None:flags[i,j]|=4
    return uv.astype(np.float32),flags,cosine.astype(np.float32)
def file_sha(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for chunk in iter(lambda:f.read(1<<20),b''):h.update(chunk)
    return h.hexdigest()
manifest=dict(revision='R005A',source_scene=src.name,source_sha256=file_sha(src),axes='+X fore +Y port +Z up; meters',
              camera_mode=mode,camera_status=status,actual_calibration=False if not(args.calibration or args.rig) else None,
              nominal_fps=args.fps,camera_target_m=target.tolist(),camera_radius_m=args.distance_m if mode=='full_sphere' else None,
              solid_angle_total_sr=4*math.pi if mode=='full_sphere' else None,solid_angle_per_sample_sr=4*math.pi/V if mode=='full_sphere' else None,
              cameras=camera_manifest,emitter_ids=[x[0] for x in specs],
              emitters=[dict(id=id,color=c,normal_body=list(n),state=state,normal_status='provisional nominal outward normal') for id,c,n,state in specs],
              flags={'1':'in_frame_positive_depth','2':'front_hemisphere','4':'unoccluded_ray (tested only if bits 1 and 2 set)','7':'predicted direct visible'},
              visibility='binary geometric direct visibility only; no reflected glow, exposure, brightness, lens PSF, rolling shutter or floor occlusion.',
              pose_model='stationary stage cameras; root estimated from common-support toe anchors; push-up pitch/height fit; not dynamics or measured motion.',
              source_sdk=data['source_commit'],physical_mesh_count=len(physical),test_only=bool(args.limit_frames),actions={})
# Preview retains a subset of evenly distributed camera directions. Full NPZ stores every direction.
P=np.unique(np.linspace(0,V-1,min(args.preview_views,V),dtype=int))
preview=dict(cameras=[camera_manifest[i] for i in P],emitters=manifest['emitters'],actions={},status=status)
stage_start=time.monotonic()
for name in ('forward','turn_left','push_up'):
    ts,keys,st,clipped,period=samples(name)
    T=len(ts);uv=np.empty((T,V,E,2),np.float32);flags=np.empty((T,V,E),np.uint8);cosine=np.empty((T,V,E),np.float32)
    pts=np.empty((T,E,3),np.float32);nr=np.empty_like(pts);root=np.empty((T,4,4),np.float32)
    prev=None;prev_R=np.eye(3);prev_t=np.zeros(3);last_st=None;first=None
    for i,(angles,stance) in enumerate(zip(keys,st)):
        feet=pose(angles)
        if first is None:
            f,h=feet[:2].mean(axis=0),feet[2:].mean(axis=0);initial_pitch=math.atan2(float(f[2]-h[2]),float(f[0]-h[0]))
            first=(feet@ry(initial_pitch).T).mean(axis=0) if name=='push_up' else feet.mean(axis=0)
        Q,t=root_transform(name,feet,stance,prev,last_st,prev_R,prev_t,first)
        prev=feet@Q.T+t;last_st=stance;prev_R=Q;prev_t=t
        root[i]=np.eye(4);root[i,:3,:3]=Q;root[i,:3,3]=t
        centers=np.array([tuple(o.matrix_world.translation) for o in markers])
        points=centers@Q.T+t
        norm=np.array([x[2] for x in specs])@Q.T
        pts[i]=points;nr[i]=norm
        bv=mesh_bvh(Q,t);uv[i],flags[i],cosine[i]=observations(points,norm,bv)
        if i%max(1,T//8)==0 or i==T-1:print(f'{name} frame {i+1}/{T} | {time.monotonic()-stage_start:.1f}s',flush=True)
    file=out/(name+'.npz')
    np.savez_compressed(file,t_s=ts,angles_rad=keys,stance=st,root_T_world_from_model=root,
                        emitter_world_m=pts,normal_world=nr,pixel_uv=uv,flags=flags,hemisphere_cosine=cosine,
                        camera_centers_m=C,R_world_to_camera=R,K=K,distortion=D,width=W,height=H)
    direct=(flags==7);baseline=direct[:,:,:8]
    rec=dict(file=file.name,sha256=file_sha(file),frames=T,views=V,emitter_count=E,period_s=period,clipped_key_values=clipped,
             normal_direct_count=int(baseline.sum()),normal_visibility_histogram=np.bincount(baseline.sum(axis=2).ravel(),minlength=9).tolist(),
             normal_visible_per_emitter={id:int(baseline[:,:,i].sum()) for i,id in enumerate(normal_ids)},
             root_advance_m=(root[-1,:3,3]-root[0,:3,3]).tolist(),
             root_yaw_delta_deg=float(np.degrees(np.arctan2(root[-1,1,0],root[-1,0,0])-np.arctan2(root[0,1,0],root[0,0,0]))))
    manifest['actions'][name]=rec
    # Store compact projected coordinates for all visible points only, null if invalid.
    a=uv[:,P];f=flags[:,P];safe=np.nan_to_num(a,nan=0,posinf=0,neginf=0)
    safe=np.clip(safe,-100000,100000).round(1)
    preview['actions'][name]=dict(t=ts.round(3).tolist(),uv=safe.tolist(),flags=f.tolist())
    print(f'PASS {name}: {T} frames, {V} views, {E} emitters; normal direct {rec["normal_direct_count"]}',flush=True)
manifest['runtime_s']=round(time.monotonic()-stage_start,3)
(out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
template=Path(__file__).with_name('viewer_template.html').read_text()
(out/'preview.html').write_text(template.replace('__PONY_DATA__',json.dumps(preview,separators=(',',':'),allow_nan=False)))
print(f'PASS R005A: three actions; {V} viewpoints, {E} emitters. See {out}/manifest.json and preview.html',flush=True)
