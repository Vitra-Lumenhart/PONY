"""Run in Blender background on existing .blend; print marker geometry only.
Never saves or modifies scene data. Units converted using scene scale_length.
"""
import bpy
import json
import re

scene=bpy.context.scene
bpy.context.view_layer.update()
depsgraph=bpy.context.evaluated_depsgraph_get()
rigs=[o for o in scene.objects if o.type=="ARMATURE" and "base_link" in o.pose.bones]
scale=float(scene.unit_settings.scale_length)
base=None
if len(rigs)==1:
    rig=rigs[0].evaluated_get(depsgraph)
    base=rig.matrix_world @ rig.pose.bones["base_link"].matrix
    base=base.inverted_safe()
rows=[]
for o in sorted(scene.objects,key=lambda o:o.name):
    if not o.name.startswith("MARK_"):
        continue
    ev=o.evaluated_get(depsgraph)
    p=ev.matrix_world.translation
    marker_id=re.sub(r"\.\d{3}$","",o.name[5:])
    colors=[]
    for slot in o.material_slots:
        if slot.material:
            n=slot.material.name.lower()
            colors.extend(c for c in ("red","amber","green") if n.endswith("_"+c))
    rows.append(dict(marker_id=marker_id,object_name=o.name,
                     color=colors[0] if len(set(colors))==1 else None,
                     provisional=bool(o.get("provisional",True)),
                     world_m=[round(v*scale,7) for v in p],
                     base_link_m=[round(v*scale,7) for v in base@p] if base is not None else None))
dupes=sorted({r["marker_id"] for r in rows if sum(s["marker_id"]==r["marker_id"] for s in rows)>1})
ids={r["marker_id"] for r in rows}
print("=== PONY LED INVENTORY ===")
print(json.dumps(dict(schema="pony.blender.led_inventory.v1",scene_unit_scale=scale,
                      base_link_resolved=base is not None,markers=rows,
                      duplicate_ids=dupes,
                      rear_sound_pair_named=all(x in ids for x in ("SOUND_RED","SOUND_GREEN")),
                      registration_verified=False,scene_written=False),indent=2))
