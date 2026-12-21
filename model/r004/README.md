# R004E — owner-observed electronics correction (review checkpoint)

Apply to the owner's locally inspected `PONY_Joel_Reference_R004D.blend`, not the public R002 scene. R004D and R004B board transforms remain unchanged. This patch creates inspection geometry, not a render or a calibrated optical atlas.

- +X fore, +Y port, +Z up; Blender meters, receipt mm.
- Sound Direction Sensor long axis is fore/aft. The narrow aft edge reaches the aft spacer pair, not the overhanging Pi/HAT rear. Aft hole axis X=-16.707 mm; RJ45 rear X=-43.207 mm. Board envelope 64 × 55 × 1.6 mm, 3 mm hole-to-edge allowance, 4.8 mm inboard LED offsets are provisional. Green port, red starboard.
- MSTA amber sits on the MCU side of PWM4. The GLB labels groups PWM1/2/3, so the middle-bank endpoint `PWM2_0` is the default numbering hypothesis; if the silkscreen shows the other endpoint, rerun with `--pwm4 PWM2_3`. Neither offset nor exact endpoint is independently measured.
- HAT power On green is a provisional point inboard of PowerSwitch, not a verified package center.
- Ethernet jack shell identified by its 21.2 × 15.6 × 13.5 mm geometry. Correct marker type is spherical, same 1.8 mm radius as R004D. Two markers at the bottom of the rear-facing RJ45, amber inboard, green outboard; offsets provisional. Hide named legacy squares/balls and small colored standalone objects near the top of the jack. Never modify the combined Pi mesh destructively; if squares are embedded in that mesh they require further inspection.
- Restore approximate vertical IMU PCB at the previous +Y side candidate location (20 × 20 mm envelope); mounting orientation, dimensions, chip/power LED locations and LED color remain provisional. Preserve the chest and Pi PWR/ACT markers.
- No render lights are created. New markers are separate round mesh objects hidden from renders. The JSON receipt records all 11 replacements/additions, not the entire emitter inventory.

## Owner review on Gram

From the existing local PONY repo, download the script from the current GitHub revision without checking out or replacing local CAD. Use a new output path; the patch refuses to overwrite an existing scene. Blender must open the owner's actual R004D file. Save any unsaved local corrections to R004D first if desired; this will use the on-disk scene.

```bash
cd ~/Blender/PONY
git fetch origin main
stage=$(mktemp -d)
git show origin/main:model/r004/patch_r004e.py > "$stage/patch_r004e.py"
blender -b "$PWD/model/PONY_Joel_Reference_R004D.blend" \
  --python-exit-code 1 --python "$stage/patch_r004e.py" -- \
  --output "$PWD/model/PONY_Joel_Reference_R004E.blend"
rm -rf "$stage"
```

Review the rear view (USB vs RJ45, both round spheres at lower corners), top view (MSTA vs numbered PWM4 and green PWR), under-Pi view (narrow aft edge and port/starboard pair), and side view (IMU). The companion JSON is the geometry receipt. The source .blend is not changed.

Validation performed on Blender 4.3.2: a fixture recreated actual R004B exported Pi/HAT meshes and applied the R004D translation, with a base-link armature and representative legacy marker objects. The patch saved and checked 11 uniquely named spherical markers, retired six representative legacy objects, and checked their world-space centers. The user's Blender 5.2.4 scene itself was not accessed and must be reviewed before release or publication of optical results.
