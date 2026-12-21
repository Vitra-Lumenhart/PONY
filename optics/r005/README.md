# PONY R005A — spherical optical movement lab

R004G is the accepted mechanical/marker reference. This scanner opens it read-only and generates an atlas of color-labelled point projections, outward emitter orientation, geometric occlusion, and time tracks. It does not add lights, save a modified blend, render photometry, or operate a physical robot.

## Run
From the PONY checkout (Blender with bundled NumPy; no network access required after fetching the source):
```bash
blender -b model/PONY_Joel_Reference_R004G.blend --python-exit-code 1 \
  --python optics/r005/scan_lab.py -- \
  --output "$HOME/Blender/PONY-lab/R005A_CA42_4PI" \
  --views 4096 --distance-m 1.25 --profile all
```
Choose a fresh output directory; no overwrite. Open its preview.html in any local browser. It previews 128 of the 4096 directions, with frame scrubbing and loop playback; the complete samples are stored in the NPZ files. Leave the USB/panel toggles off for ordinary operation. Use --views 256 for a quicker scan, or --profile normal to omit optional markers. --limit-frames is explicitly test-only.

## Three motions
* forward: a forward walking cycle, nominal 50% speed, with estimated ground-relative displacement.
* turn_left: left walking-turn cycle, with estimated ground-relative yaw.
* push_up: one leg-driven push-up cycle, with estimated torso pitch and height.
Numerical servo samples derived from the pinned upstream SunFounder PiDog SDK (https://github.com/sunfounder/pidog/tree/cee4bff0874641143c1dad101a40ba88897a4c20). Source is GPL-2.0; no upstream source files are redistributed here. extract_lab_actions.py regenerates the numeric samples from independently obtained pidog package files (walk.py, pidog.py, actions.py), with SHA-256 checks and reviewed math-only extraction. Servo timing uses nominal speed and a 30 Hz keyframe grid, resampled at 15 Hz. The estimated support-toe transform is a kinematic approximation, not a simulated dynamics or calibrated ground-contact model. Motions progress in fixed stage coordinates, not camera-tracked body coordinates. The optical preview loops each cycle by repeating from its initial sample; it does not claim continuous ground-relative locomotion across the reset.

## Optical observations
Baseline profile (8): HAT_BAT1 amber, HAT_BAT2 amber, HAT_MSTA amber, HAT_PWR green, PI_PWR red, SOUND_R red, SOUND_G green, IMU_PWR red. HAT_CHG red is USB-only; the 11 RGB panel positions are optional and carry generic RGB channel identity rather than assuming a particular color program. PI_ACT, Ethernet, and other unconfirmed lights are excluded. Nominal LED face normals are provisional. Markers mark optical centers; not physical bulbs. Direct geometric line-of-sight is tested using evaluated scene triangles. Reflections (including the sound board's glow from beneath the Pi), translucency, lens PSF, exposure, rolling shutters, color response, brightness and the lab floor are not included.

## Cameras
Full-sphere mode uses a Fibonacci distribution of 4096 nearly equal-solid-angle camera centers, each at 1.25 m from the initial target (0,0,0.11) m. All 4π steradians are sampled, including below the floor plane (mathematical samples rather than practical floor-obstructed lab views). Default CA42-01 *candidate* stream geometry is 2304×1296, 15 fps. Horizontal optical FOV 80°, square pixels, zero distortion, centered principal point are **assumptions**, not measured camera specifications. Do not confuse pan/tilt range with optical FOV.

Pass --calibration calibrated.json to use a supplied single-camera model at every spherical direction. Required keys: width, height, fx, fy, cx, cy, distortion (five Brown–Conrady coefficients k1,k2,p1,p2,k3), optional fps. Focal lengths and principal point are in full-resolution pixels, not millimeters. For real bifocal comparison pass --rig rig.json instead; its top-level cameras list contains at least two objects, each with a unique name, the same intrinsic keys, center_m [x,y,z], R_world_to_camera (3x3 proper rotation). All poses must be registered into the same scene/stage coordinates (+X fore, +Y port, +Z up, meters). Camera axes: +x right, +y down, +z forward; projection uses q = R_world_to_camera @ (p_world - center_m). --fps selects the common temporal sampling rate; a simultaneous clock/synchronization measurement is still needed for real video. Rig mode substitutes actual fixed views for the sphere; write to a different output directory.

## Files and data contract
manifest.json records source hash, active emitters and states, all camera intrinsics/extrinsics, counts, visibility totals and output hashes. Each action NPZ contains t_s [T], angles_rad [T,8], stance [T,4], root_T_world_from_model [T,4,4], emitter_world_m and normal_world [T,E,3], pixel_uv [T,V,E,2], flags and hemisphere_cosine [T,V,E], camera_centers_m [V,3], R_world_to_camera [V,3,3], K [V,4] (fx,fy,cx,cy), distortion [V,5], width and height [V]. Pixel coordinates use the stream resolution and upper-left origin. V is camera index; E is emitter order in manifest.json; T is frame index. Flags bit 1 = positive depth and in frame, bit 2 = outward-facing, bit 4 = unoccluded ray (tested only when bits 1 and 2 are set); value 7 = directly visible. Non-visible predictions are not detections. Use both cameras' timestamp-matched projections later for association and reconstruction, not independent timestamps or a brightness threshold alone.

Run verification with Python+NumPy:
```bash
python3 optics/r005/verify_atlas.py "$HOME/Blender/PONY-lab/R005A_CA42_4PI"
```
The scanner and validator were tested on a reconstructed R004G-compatible fixture. Authoritative measurements must be generated against the owner-approved R004G blend itself; the fixture is not a substitute for it.
