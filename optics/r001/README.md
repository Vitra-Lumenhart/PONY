# PiDog V2 optical digital twin — R001 · simulation baseline
21 Dec 2026 | Local/standalone, Blender 4.3.2, metric coordinates.

Open PiDog_V2_Reference_R001.blend in Blender. The rig is named PiDog | 12 revolute joints. In Pose Mode select a named joint and rotate on its **local Y axis** (bone Y has been aligned with the corresponding URDF axis). Rotation locks and limits are software-envelope visualization only. The root is at 88 mm above origin; X forward, Y left, Z up. Pose shown is an analytical standing example with head visually leveled, not the measured robot. The mechanical panels are separate bone-parented solid meshes. The sample does not contain a hardware command interface, a physical contact solver, or calibrated collision envelopes.

Open index.html directly in a modern browser for the offline atlas. It contains all 4096 views (nearest sampled view, not interpolation), and no internet dependency. optical_atlas.csv.gz is a gzip-compressed CSV with one row per emitter/view, including invisible emitters. emitters.json records fixed base-link coordinates and normals; joints.json records joint frames, axes, pins and nominal software limits. build.py regenerates the model, atlas, and initial render. make_lookup.py regenerates the offline HTML from the atlas. verify.py reopens the blend for FK and emitter coordinate checks. None of these scripts activates physical devices. Run Blender in a scratch folder; the builder clears the active scene and writes outputs beside itself.

## Source provenance and evidence
- EvanJayChou/pidog_rl_policy, tree 4ed43f09c380c28116cfc676a98526319c332a2c, urdf/pidog.urdf blob 4ff32142c4485ed4c1f0cf40a69ce0e5ed4fde81. https://github.com/EvanJayChou/pidog_rl_policy
- Their model is primitive geometry with no CAD meshes in that tree, and no LICENSE file was present in the enumerated tree. This kit contains original generator code and factual geometric parameters, NOT their source files or meshes. Check permission before redistributing their code/URDF.
- Kinematic convention: https://github.com/EvanJayChou/pidog_rl_policy/blob/main/urdf_description/README.md ; measurement gaps: https://github.com/EvanJayChou/pidog_rl_policy/blob/main/urdf_description/MEASUREMENTS.md
- SunFounder PiDog V2 assembly manual Z0111V20. Page 1 inventory and steps 1–28, page 2 steps 29–74. Mesh silhouettes interpreted from drawings, not traced as manufacturer CAD. Kit includes metal plates A–Q, acrylic stand and small parts, 12 servos, camera, ultrasonics, touch, IMU, sound board, Robot HAT 5, battery, RGB board. https://docs.sunfounder.com/projects/pidog/en/latest/index.html
- RGB chest board: 11 3535 emitters in a row. https://docs.sunfounder.com/projects/pidog/en/latest/hardware/cpn_rgb_board.html
- HAT V5: charging, power, two battery-level indicators, user LED. https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/robot_hat_v5/features.html
- SF006PRO: https://docs.sunfounder.com/projects/pidog/en/latest/_shared/component/cpn_servo_sf006pro.html. Manufacturer 13.5±0.5 g, rated torque 0.75 kgf·cm (0.0735 N·m), stall ≥5 kgf·cm (≥0.490 N·m), no-load ≤0.17 s/60° at 5V; do not confuse stall and continuous/rated torque. Verify actual servo label; upstream 0.2 N·m is an estimate, not a safe sustained limit.

## Confidence register: what is and isn't accurate
| Subject | R001 status |
|---|---|
| Hip positions | Source-derived rectangle 117×98 mm (centers, not body envelope) |
| Link pivot distances | Source-derived 42 mm, 76 mm |
| Leg axes | Source-derived +Y sagittal, knee rest transform -90°; mirror right command signs separately |
| Head | Yaw Z, roll X, pitch Y; upstream +45° offset, coincident pivot approximation. Physical gimbal offsets unknown; displayed head leveled with -45° pose. |
| Tail | Upstream pivot -68.5,0,20 mm and +Y modeled axis; approximate, physical wag axis unverified. Original URDF cylinder orientation appears inconsistent with its rearward center; reconstruction uses rearward plate, no assertion that actual hardware matches axis. |
| Chassis 145×100×45 | Upstream estimated envelope, not physical measurement; visual board stack extends above this |
| Plates A–Q | Semantically represented by distinct or grouped panels/brackets; R001 omits exact hole patterns, acrylic stand, most fasteners, complex bends, tolerances, cable runs, true surface finish and some intermediate brackets. Part labels approximate; not manufacturing CAD. |
| Servos | 12 case proxies, hubs/shafts and representative horns; actual housings, shaft offset and mounting tabs still require dimensioned drawings. |
| LEDs | 11 chest RGB, 5 HAT, 2 Pi candidate positions. Counts from kit/board descriptions; spacing, orientation, actual colors, on/off states and mounting position are unmeasured. Chest plane is a vertical proxy; manual indicates carrier slope needs recovery. No camera can yet assume these coordinates are accurate. |
| Mass/inertia | Not entered as validated physics; Chou's 581 g total and estimates require measurement. |
| Optics | Ideal geometry, not device-specific lens model or photometric fit. |

## Atlas
4096 seeded Monte Carlo samples; uniform solid angle (uniform sin elevation), roll uniform ±180°, log-uniform distance 0.25–5 m, focal length 3–18 mm, focus distance log-uniform 0.2–8 m, f-number 1.8–8. Ideal 6.4×3.6 mm reference sensor, normalized pixel plane, 1920×1080 circle-of-confusion pixel scale. Object fixed in simulated stance. Each candidate records projection, depth, cosine, inverse-square relative flux, thin-lens blur and raycast occlusion. Flux has arbitrary units and is not a calibrated camera brightness or detection probability. All LEDs assumed potentially emitting; occlusion uses approximate geometry. There is no spectral response, rolling shutter, noise, reflections, sensor lens distortion, automatic exposure, focus breathing, ISP bloom, scattering, multiple bounce light transport, motion blur, or actual detectability classifier. Focal length and focus distance are different variables. Camera parameters must be calibrated for different sensors. Results are finite samples, not exhaustive coverage of a continuous manifold.

Measured LED coordinates, orientation and exposure brackets are gating requirements before using the atlas to localize a real dog. The 11 chest lights are collinear, so a static pattern alone is insufficient for robust full 6DoF pose. Add non-collinear known landmarks and body-board markers; use unique temporal patterns when user-authorized, calibrated camera intrinsics and robust PnP hypotheses. Compare detected results with held-out views and use uncertainty/abstention, including when multiple hypotheses fit. Full Cycles Monte Carlo light transport is a later targeted optical experiment using measured emitter intensity/spectrum, angular distribution, lens response and surface reflectance. Do not train on the proxy as truth.

## Next revision
1. Source exact vendor dimensional drawings and V2 mechanical meshes if available with clear permission. Use assembly photos with scale or calipers, independently fit joint centers and shaft offsets from multiple angles. Mount plates, apertures, cable routing and fasteners from calibrated multi-view references.
2. Locate each actual board LED with an orthographic/rectified view and scale; note which LEDs are independently controllable and which indicators vary with power/network. Fit chest-board tilt, pitch and camera-relative orientation; measure emission angular profiles and dynamic range via bracketed exposures. Do not automatically capture or upload images.
3. Qualify camera intrinsics, actual FOV, distortion, exposure, focus distance, sensor pixel pitch and PSF. Generate pose-stratified samples plus deliberate occlusion and near/far extremes over several safe joint configurations. Use synthetic image validation against known view and physical camera recordings only with explicit consent.
4. Refine model and export a new validated URDF with original meshes, measured collision/inertia, and software-versus-physical joint limits. Separate Blender animation controls and physical signed commands; no live actuation from atlas.

## Acceptance
R001: built and saved natively in Blender, read back 13 bones (12 revolute + root), measured four analytic hip→knee pose residuals < 1 micrometre, verified all 18 candidate emitter transforms after reopening. 73,728 finite observations in 4096 views, 20,129 geometrically visible, 38,058 back-facing, 11,798 occluded, 3,743 out of frame. These are simulated numbers only. Geometry, optical response and actual robot dimensions not accepted yet. Reported head/neck and tail axes remain hypotheses per upstream.
