import bpy, math, json, os, sys
from mathutils import Vector, Quaternion
from pathlib import Path

OUT = Path(__file__).resolve().parent
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
for c in list(bpy.data.collections):
    bpy.data.collections.remove(c)
sc = bpy.context.scene
sc.unit_settings.system='METRIC'
sc.unit_settings.length_unit='METERS'
sc['project']='Vitra — Known World / R001'
sc['coordinate_authority']='Origin is center of dining-room recessed light aperture; X/Y heading and all other coordinates provisional.'
sc['privacy']='Geometry-only. No source image packed, no image acquisition, no audio, no household event history. Device identifiers replaced with demonstration aliases.'
sc['scale_status']='UNSURVEYED. Metres are nominal. Never use for physical robot clearance.'
sc['evidence_date']='2026-12-21'

def coll(name):
    c=bpy.data.collections.new(name); sc.collection.children.link(c); return c
origin=coll('00 | Datum — ceiling light')
geom=coll('10 | Observed features — provisional geometry')
hyp=coll('20 | Unverified extent — editable hypotheses')
cams=coll('30 | CLOARKS — uncalibrated')
pony=coll('40 | PONY — proxy only')
field=coll('50 | Optical field — empty sample space')
pr=coll('90 | Presentation — synthetic only')

def mat(n, rgb, metal=0, rough=.65, alpha=1):
    m=bpy.data.materials.new(n); m.diffuse_color=(*rgb,alpha); m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF'); p.inputs['Base Color'].default_value=(*rgb,1); p.inputs['Metallic'].default_value=metal; p.inputs['Roughness'].default_value=rough
    return m
m_floor=mat('Warm grey | floor hypothesis',(.31,.28,.25))
m_wall=mat('Ivory | observed wall',(.67,.66,.61))
m_trim=mat('Warm white | trim',(.85,.82,.74))
m_window=mat('Slate blue | window proxy',(.12,.23,.30),.05,.30)
m_rail=mat('Dark wood | railing',(.16,.088,.05))
m_sofa=mat('Muted violet | sofa proxy',(.22,.19,.29))
m_table=mat('Ash | table proxy',(.34,.29,.235))
m_gold=mat('Gold | datum',(.95,.57,.16),.2)
m_blue=mat('CLOARKS A',(.12,.48,.81),.25)
m_purple=mat('CLOARKS B',(.48,.24,.72),.25)
m_dog=mat('PONY proxy',(.57,.63,.68),.28)
m_dark=mat('Dark neutral',(.065,.078,.09))
m_stair=mat('Stairs | assumed run',(.37,.32,.27))

def move(obj, c):
    for old in list(obj.users_collection): old.objects.unlink(obj)
    c.objects.link(obj)
    return obj

def stamp(obj, status='PROVISIONAL', evidence='', notes=''):
    obj['status']=status; obj['evidence']=evidence; obj['notes']=notes
    return obj

def cube(n, xyz, dim, material, collection=geom, evidence='', notes='', bevel=0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=xyz); o=bpy.context.object
    o.name=n; o.dimensions=dim
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    move(o,collection); o.data.materials.append(material)
    stamp(o,evidence=evidence,notes=notes)
    if bevel:
        mod=o.modifiers.new('Soft proxy edge','BEVEL'); mod.width=bevel; mod.segments=2
        mod=o.modifiers.new('Weighted normals','WEIGHTED_NORMAL')
    return o

def line(n, points, material, collection, radius=.012, evidence='', notes=''):
    cu=bpy.data.curves.new(n,'CURVE'); cu.dimensions='3D'; cu.resolution_u=1; cu.bevel_depth=radius; cu.bevel_resolution=1
    s=cu.splines.new('POLY'); s.points.add(len(points)-1)
    for p,co in zip(s.points,points): p.co=(*co,1)
    o=bpy.data.objects.new(n,cu); collection.objects.link(o); cu.materials.append(material); stamp(o,evidence=evidence,notes=notes); return o

def ring(n, center, radius, material, collection, width=.015):
    pts=[(center[0]+radius*math.cos(i*math.tau/64),center[1]+radius*math.sin(i*math.tau/64),center[2]) for i in range(65)]
    return line(n,pts,material,collection,width)

def empty(n,xyz,c,size=.20):
    o=bpy.data.objects.new(n,None); c.objects.link(o); o.location=xyz; o.empty_display_type='PLAIN_AXES'; o.empty_display_size=size; return o

def label(n, body, pos, size, material, c=pr, flat=True):
    d=bpy.data.curves.new(n,'FONT'); d.body=body; d.size=size; d.align_x='CENTER'; d.align_y='CENTER'
    o=bpy.data.objects.new(n,d); c.objects.link(o); o.location=pos; d.materials.append(material)
    return o

def camera(n, loc, target, material=None, fov=68, collection=cams):
    d=bpy.data.cameras.new(n); o=bpy.data.objects.new(n,d); collection.objects.link(o)
    o.location=loc; o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
    d.lens_unit='FOV'; d.angle=math.radians(fov); d.clip_start=.05; d.clip_end=40; d.display_size=.32
    if material:
        body=cube(n+' | housing proxy',loc,(.15,.13,.17),material,collection,notes='Camera body shape and mounting position are illustrative.',bevel=.025)
        body.rotation_euler=o.rotation_euler
        p=Vector(loc); q=o.rotation_euler.to_quaternion(); corners=[]
        length=1.1; half=math.tan(math.radians(fov/2))*length
        for x,y in [(-half,-half*.5625),(half,-half*.5625),(half,half*.5625),(-half,half*.5625)]:
            v=p+q@Vector((x,y,-length)); corners.append(tuple(v))
        for i,co in enumerate(corners): line(n+' | frustum '+str(i),[loc,co],material,collection,.009)
        line(n+' | image rectangle',corners+[corners[0]],material,collection,.009)
    return o

# Datum: physical aperture center is exactly (0,0,0); radius is a parameter, not a measured fact.
datum=stamp(empty('ORIGIN | dining recessed light aperture center',(0,0,0),origin,.35),'DATUM_DEFINED','User instruction','Aperture center defines zero. Nominal radius 0.070 m pending measurement.')
datum['nominal_aperture_radius_m']=.070
r=ring('ORIGIN | nominal aperture rim',(0,0,0),.070,m_gold,origin,.008); r['status']='NOMINAL_RADIUS'
ring('ORIGIN | datum halo',(0,0,0),.24,m_gold,origin,.012)
line('Vertical datum line',[(0,0,0),(0,0,-2.30)],m_gold,origin,.008)
ring('Origin floor projection',(0,0,-2.29),.20,m_gold,origin,.012)
for axis,v,ma in [('X',(1,0,-2.28),m_blue),('Y',(0,1,-2.28),m_purple)]:
    line('Datum '+axis,[(0,0,-2.28),v],ma,origin,.007)
    label(axis,axis,v,.13,ma,origin)
label('Datum text','0,0,0  |  CEILING LIGHT',(0,-.40,-.015),.15,m_gold,origin)

# Nominal shell is open on unseen sides; no sealed floor plan inferred.
cube('Dining & living floor | nominal support',(0,.75,-2.36),(5.9,6.1,.12),m_floor,hyp,notes='Floor extent and height are hypothetical; stair void not surveyed.')
# Saw-cut in floor is deliberately not inferred; stair rail footprint flagged separately with open outline.
cube('Window wall | observed adjacency',(0,3.75,-1.17),(5.8,.13,2.26),m_wall,geom,'A: visible window wall','Position, width and elevation not measured.')
cube('Sofa / stair backdrop wall',(-2.84,1.0,-1.17),(.13,5.5,2.26),m_wall,geom,'A/B: upholstered sofa and stair backdrop','Shared alignment is a hypothesis.')
# window proxy overlays wall, not exact opening
cube('Window glazing proxy',(1.0,3.665,-1.14),(1.77,.055,1.23),m_window,geom,'A: curtained window','Approximate visual feature; not surveyed.')
for x in [.12,1.0,1.88]: cube('Window mullion',(x,3.62,-1.14),(.055,.075,1.28),m_trim)
for z in [-1.77,-.53]: cube('Window surround',(1.0,3.62,z),(1.85,.075,.055),m_trim)
cube('Curtain proxy left',(.03,3.56,-1.11),(.18,.09,1.59),m_trim,geom,'A: drapery')
cube('Curtain proxy right',(1.97,3.56,-1.11),(.18,.09,1.59),m_trim,geom,'A: drapery')
# sofa toward +X, assumed shared feature
cube('Sofa seat',(-2.18,1.35,-1.89),(1.03,2.08,.37),m_sofa,geom,'A/B: dark upholstered seating','Single common sofa hypothesis.',.05)
cube('Sofa back',(-2.65,1.35,-1.54),(.21,2.08,.77),m_sofa,geom,'A/B: dark upholstered seating','',.045)
for y in [.39,2.31]: cube('Sofa arm',(-2.14,y,-1.64),(.95,.18,.49),m_sofa,geom,bevel=.04)
cube('Low coffee table',(-1.00,1.83,-1.92),(.91,.64,.12),m_table,geom,'A: low table in foreground','Dimensions provisional.',.015)
for x in [-1.35,-.65]:
    for y in [1.60,2.04]: cube('Coffee table leg',(x,y,-2.13),(.065,.065,.32),m_rail)
# dining table observed
cube('Dining worktable | top',(0,0,-1.57),(1.65,.91,.10),m_table,geom,'A/B: PONY supported on table','Top height nominal -1.52 m from ceiling datum.',.018)
for x in [-.70,.70]:
    for y in [-.32,.32]: cube('Dining table leg',(x,y,-1.94),(.075,.075,.65),m_rail)
# rails across back, approximate stair boundary, do not mark safety verified
for x in [-.15,.03,.21,.39,.57,.75,.93,1.11,1.29]:
    cube('Stair guard upright',(x,2.57,-1.88),(.035,.035,.86),m_rail,geom,'A: visible balusters','Positions approximate.')
for x in [-.20,1.34]: cube('Stair guard main post',(x,2.57,-1.84),(.10,.10,.98),m_rail)
cube('Stair guard top rail',(.57,2.57,-1.365),(1.65,.10,.075),m_rail)
# Boundary footprint is wire only (no fake hole cut)
line('UNSURVEYED stair opening outline',[(-.20,2.57,-2.28),(1.34,2.57,-2.28),(1.34,3.45,-2.28),(-.20,3.45,-2.28),(-.20,2.57,-2.28)],m_gold,hyp,.018,'A: stair rail/opening','Unverified outline, not usable as a fall hazard map.')
# diagonal stair rail on backdrop visible B. put rail only, stairs behind wall not invented.
line('Diagonal wall handrail B',[(-2.70,.42,-1.35),(-2.70,2.70,-.17)],m_rail,geom,.034,'B: diagonal stair handrail','Only diagonal rail proxy; stair run not surveyed.')
# PONY placeholder stand + chassis with clear metadata
cube('PONY support stand',(.32,.02,-1.47),(.34,.25,.10),m_dark,pony,'A/B: robot on supported table','Not exact kit geometry.',.012)
cube('PONY chassis proxy',(.32,.02,-1.30),(.30,.20,.15),m_dog,pony,'A/B: PONY','Replace with existing optical twin; no joints or LED coordinates inferred.',.018)
cube('PONY head proxy',(.51,.02,-1.20),(.12,.13,.13),m_dog,pony,bevel=.024)
for x in [.21,.43]:
    for y in [-.075,.115]:
        line('PONY leg proxy',[(x,y,-1.32),(x+.035,y,-1.43),(x-.015,y,-1.50)],m_dark,pony,.017)
# Cameras deliberately not solved. No hidden photos.
a=camera('CLOARKS_A | DEMO_A',(-.95,-1.40,-1.17),(-.55,2.70,-1.36),m_blue,70)
b=camera('CLOARKS_B | DEMO_B',(1.62,-.15,-1.09),(-2.25,1.28,-1.44),m_purple,70)
for cam,e in [(a,'Screenshot left; railing/window and table at right'),(b,'Screenshot right; PONY foreground, sofa and diagonal rail')]:
    stamp(cam,'POSE_UNSOLVED',e,'FOV 70 degrees and position deliberately provisional. No triangulation or metric fit performed.')
    cam['intrinsics_status']='UNKNOWN'; cam['pose_status']='UNSOLVED'
label('Camera A floor label','A  |  DEMO_A',(-.95,-1.40,-2.26),.14,m_blue)
label('Camera B floor label','B  |  DEMO_B',(1.62,-.15,-2.26),.14,m_purple)
label('Floor label living','LIVING / WINDOW',(.0,3.24,-2.27),.16,m_trim)
label('Floor label dining','DINING / PONY',(0,-.82,-2.27),.16,m_trim)
label('Stair label','STAIR EDGE ?',(0.55,2.86,-2.26),.13,m_gold)
# Open boundary: dashed lines on floor, not false wall.
for i in range(12):
    x=-2.8+i*.47
    line('Unobserved front extent '+str(i),[(x,-2.27,-2.29),(x+.23,-2.27,-2.29)],m_gold,hyp,.009)
for i in range(12):
    y=-2.25+i*.48
    line('Unobserved side extent '+str(i),[(2.85,y,-2.29),(2.85,y+.24,-2.29)],m_gold,hyp,.009)
# Semantic optical field anchors only. No measured field values or spectrum.
for name,pos in [('Datum chamber',(0,0,-1.52)),('Living candidate',(0,1.6,-1.55)),('Window candidate',(1,2.9,-1.4))]:
    o=empty('UNSAMPLED | '+name,pos,field,.12); stamp(o,'UNSAMPLED',notes='No irradiance, radiance or color values stored.')
# presentation lights only, not physical illumination estimate
def area(n,loc,target,energy,color,size):
    d=bpy.data.lights.new(n,'AREA'); d.energy=energy; d.color=color; d.shape='DISK'; d.size=size
    o=bpy.data.objects.new(n,d); pr.objects.link(o); o.location=loc; o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
area('Presentation key',(2,-4,5),(0,1,-1.5),750,(.93,.9,.83),5)
area('Presentation fill',(-3,2,4),(0,1,-1.5),500,(.65,.72,1),4)
sc.world=bpy.data.worlds.new('Synthetic presentation world'); sc.world.use_nodes=True
sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.16,.18,.23,1)
sc.world.node_tree.nodes['Background'].inputs[1].default_value=.45
overview=camera('OVERVIEW | gamemaster',(8,-10,7),(0,.75,-1.15),collection=pr)
overview.data.type='ORTHO'; overview.data.ortho_scale=9.3
sc.camera=overview
sc.render.engine='CYCLES'; sc.cycles.samples=48; sc.cycles.use_denoising=False; bpy.context.preferences.filepaths.save_version=0
sc.render.resolution_x=1400; sc.render.resolution_y=1050; sc.render.resolution_percentage=100
sc.render.image_settings.file_format='PNG'; sc.render.filepath='//Known_World_R001_preview.png'
sc.view_settings.view_transform='AgX'
# Embedded project notes
description='''Vitra — KNOWN WORLD R001 | 2026-12-21
Purpose: public editable geometric scaffold; not survey or motion-authority map.
Coordinate frame: exact semantic datum = center of dining room central recessed light aperture (0,0,0). Z up, floor nominal -2.30m. +Y toward window; +X right in nominal plan. Aperture radius=70mm placeholder; table top approximately 1.52m below datum, from prior context, not measured tonight.
All positions, sizes, wall alignments, camera poses and frusta are hypotheses. Semantic features were observed in user-supplied two-view screenshot; no pixel correspondence fit or camera calibration was run. A and B may not view the same sofa; currently represented as one tentative feature.
Orange dashed boundaries/rail outline are unresolved. Never use for PONY safety, navigation, floor drop or contact decisions.
Public interior geometry only. Camera identifiers are aliases. No screenshot is packed or exported; no photographic textures; no human data. Presentation lights are illustrative, not observed light measurements.
Next: acquire one known scale and actual aperture diameter, calibrate intrinsics and solve two camera poses from stationary common landmarks, update gimbal transforms, link authoritative PONY optical twin, then add directional multigroup sample results only after authorization.
'''
t=bpy.data.texts.new('READ ME | project authority'); t.write(description)
(OUT/'README.md').write_text(description)
manifest={
 'title':'Vitra — Known World','revision':'R001','date':'2026-12-21',
 'datum':{'id':'dining_recessed_light_center','xyz_m':[0,0,0],'status':'user_defined','radius_m':.07,'radius_status':'placeholder','axes':{'X':'nominal plan right','Y':'toward window','Z':'up'},'floor_z_m':-2.30,'floor_status':'hypothesis'},
 'evidence':{'source':'user-supplied screenshot 2026-12-21, two live views','retained_image':False,'A':['window and curtains','sofa','low table','stair rail','dining table and partial PONY'],'B':['sofa','diagonal handrail','dining table','PONY'],'common_sofa':'hypothesis'},
 'camera_estimates':[{ 'id':x.name,'location_m':list(x.location),'quaternion_wxyz':list(x.rotation_euler.to_quaternion()),'horizontal_fov_deg':70,'status':'unsolved provisional'} for x in [a,b]],
 'objects':[{'id':o.name,'collection':o.users_collection[0].name,'location_m':list(o.location),'dimensions_m':list(o.dimensions),'status':o.get('status','illustrative'),'evidence':o.get('evidence',''),'notes':o.get('notes','')} for o in sc.objects if o.get('status')],
 'field':{'status':'unsampled','model':'directional spectral groups on adaptive simplicial mesh','samples':[]},
 'access_policy':'public geometry only; no recorded imagery, audio or movement history; not a safety map'
}
(OUT/'world_manifest.json').write_text(json.dumps(manifest,indent=2))
# Set solid view with material colors and overview orientation in saved UI.
for screen in bpy.data.screens:
    for ar in screen.areas:
        if ar.type=='VIEW_3D':
            sp=ar.spaces.active; sp.shading.type='SOLID'; sp.shading.color_type='MATERIAL'
            sp.region_3d.view_rotation=overview.rotation_euler.to_quaternion(); sp.region_3d.view_distance=11
            sp.region_3d.view_location=Vector((0,.75,-1.1)); sp.region_3d.view_perspective='ORTHO'
            sp.overlay.show_floor=False; sp.overlay.show_axis_x=False; sp.overlay.show_axis_y=False
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'Known_World_R001.blend'),compress=True)
print('SAVED', len(sc.objects),'objects',len(bpy.data.images),'image datablocks')
if '--render' in sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else False:
    bpy.ops.render.render(write_still=True)
