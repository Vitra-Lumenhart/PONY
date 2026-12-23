# R040 — measured LED maps and Blender ray overlays

## Existing model and UI
This extends R007J/R035 and R004G/R005A. It does not create a new dog or
replace its animation. R004G already defines SOUND_R and SOUND_G.
The accepted animated .blend is the owner-generated R004G file; the
repository contains its build/patch scripts. The overlay loads that file,
requires its eight baseline emitter IDs and existing animated base_link
rig, verifies the original action's keyframes/modifiers, and saves a
separate derived scene. Never overwrite the original.

Patch a local R035 server with tools/cloarks_led_map.py patch INPUT OUTPUT;
run its --self-test, then replace the old local server using --port 8772.
Root and /triad are now the original Gaussian triad page. /room preserves
the light-field page, /stream and /fit preserve their existing API. A
Full-field LED map button freezes an exact same-frame RAM preview with
coarse regions and 3-sigma ellipses; Resume live returns to original
triad tracking. No images are stored by numerical capture.

Capture with tools/cloarks_led_map.py capture --frames 1 (full fits) or
--coarse --frames 10 (fast response regions for future sweep sampling).
This issues zero motor commands: continuous motor/video ownership is
not yet solved. Coarse response regions can remain usable while blurred.
Each map is tagged with camera, run UUID, sequence and local decoder
arrival time (not sensor exposure time).

## Thresholds and meaning
Coarse color regions use R007J's soft RGB hue responses, high-pass
response >= max(13, median + 3 robust noise sigma), and code response >20.
The Gaussian fit reuses R007J's fitter and its stricter original quality
criteria (including SNR >=4). The three-sigma spatial radii are
3*FWHM/2.354820045, distinct from FWHM itself and not centroid uncertainty.
A 2-D Gaussian ellipse at that radius encloses about 98.9% of an ideal
untruncated 2-D Gaussian. Coarse regions without fits stay separate.
Candidate/fitter budgets are 128 regions and 24 fit attempts per band;
this is not a complete spectral or spatial radiometry measurement.

## Blender ray visualization
Run against the actual owner-approved R004G .blend, not a newly generated
model. optics/r005/observed_rays.py --demo --output NEW.blend shows
synthetic lines from two fixed virtual cameras to the actual animated
marker positions. Their convergence is by construction, not calibration.
In measured mode pass --maps BUNDLE.json --rig REGISTERED.json
--model-frame N --output NEW.blend. Uses R005 world metres and the
OpenCV right/down/forward projection; undistorts pixels and draws center
rays plus major/minor three-sigma boundary rays. It never snaps the ray
to an assumed marker and never moves the model to fit the observations.

REGISTERED.json requires registration_verified:true and cameras entries
with R005 intrinsics width,height,fx,fy,cx,cy, five Brown-Conrady distortion
coefficients, center_m, R_world_to_camera, plus name=A/B, source_run and seq
matching each map exactly, model_frame matching the registered dog pose.
Optional clock_id and acquisition_time_s from a qualified shared clock
allow exploratory pairwise ray intersections within 50 ms, subject to
parallax and a 25 mm ray-gap gate. Same color is not verified identity.
The decoder arrival clock alone does not establish capture synchronization.
The receipt reports candidate ray-to-marker misses, crossing candidates,
and skipped unregistered maps. The physical calibration and pose tagging
must still be performed; no made-up extrinsics are supplied.

Keep home calibration and receipts private. Only code and synthetic
fixtures belong in the public project.
