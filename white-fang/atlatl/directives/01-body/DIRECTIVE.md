# 01 · The Body of Light

> Can the lights on a robot reveal how accurately it was assembled?

**White Fang / ATLATL** · Joel Baptista · 2026-12-26  
**Page** `/atlatl/01.html` · **Stage** research directive, static illustration · **Decision** Optical metrology of an articulated body

[All directives](../README.md) · [Plate source](../../plates.txt) · [Canvas source](../../art.js) · [Page generator](../../build.py)

## The experiment we would offer

Will changing only board tilt remove a common signed error across several chest lights in both views? A single displaced diode should leave a different spatial signature.

**Lab inheritance.** R025 and R026 · Optical Twin and All-Light. The earlier paired model changed the assumed chest board tilt across 4,096 matched synthetic viewpoints. It also left a 117 versus 120 mm hip spacing and a 42 versus 47 mm knee offset unresolved. Keep those competing descriptions separate. The 28° carrier assumption is a hypothesis.

**Question for Joel Baptista** — Which mounting dimension would you measure first to explain this pattern?

This is an independent invitation. The guest’s axes describe our reading of the project. They imply neither endorsement nor a commitment to participate.

## Two coordinate systems

| Vitra basis | Guest basis | Vitra weight | Guest weight |
|---|---|---:|---:|
| Perception · acquire evidence | Mechanical geometry | 2 | 3 |
| Representation · explain it | articulated kinematics | 1 | 2 |
| Agency · choose the next action | simulation fidelity | 0 | 1 |

The lab direction is **(2, 1, 0)** and the guest direction is **(3, 2, 1)**, in the respective column orders above. Each triple is an editorial priority sketch from 0 (peripheral) to 3 (central). Normalize each by its own Euclidean norm for display. The two orthogonal bases are local conventions. Rows indicate order only. A dot product across them has no meaning without a shared embedding. No measured principal angle is claimed.

## Reuse plan

- [Joel-Baptista/pidog_ros2 · main](https://github.com/Joel-Baptista/pidog_ros2/tree/main) · [reviewed tree](https://github.com/Joel-Baptista/pidog_ros2/tree/1e207df947c814a96358539da2b98d189b2f0d2e)
- Revision `1e207df947c814a96358539da2b98d189b2f0d2e` · [entry point](https://github.com/Joel-Baptista/pidog_ros2/blob/1e207df947c814a96358539da2b98d189b2f0d2e/pidog_description/setup.py)
- [Root terms](https://github.com/Joel-Baptista/pidog_ros2/blob/1e207df947c814a96358539da2b98d189b2f0d2e/LICENSE) · MIT. Preserve applicable notices. Check asset, data and dependency terms separately before redistribution.

Load the installed pidog_description URDF and resolve its mesh package from pidog_description/setup.py. Traverse joint transforms in SI units through PONY model/build_joel.py and the observed_rays.py projection workflow. Export link poses and a separate table of emitter mounts with survey uncertainty. Preserve the source mesh origins. Do not silently substitute the optical proxy for the mechanical model.

### PONY dependencies

- [blender-dev](https://github.com/Vitra-Lumenhart/PONY/tree/blender-dev) · [optics/r005/observed_rays.py at 7775c949b5](https://github.com/Vitra-Lumenhart/PONY/blob/7775c949b535e3cd87a81d3a1505755da6a94d5a89171db9672fcce0ce62b931/optics/r005/observed_rays.py) · Calibrated rays, distortion and closest approach.
- [main](https://github.com/Vitra-Lumenhart/PONY/tree/main) · [habitat/README.md at 4e0406791c](https://github.com/Vitra-Lumenhart/PONY/blob/4e0406791c8cd8ad6146e2a4f26f597b6450471204fff56d9a6ed15632d887b5/habitat/README.md) · Habitat acquisition, pose and storage roles.
- [cloarks-b-r007r](https://github.com/Vitra-Lumenhart/PONY/tree/cloarks-b-r007r) · [cloarks/b-r007r/peaks.c at 753d5445de](https://github.com/Vitra-Lumenhart/PONY/blob/753d5445de98237ba4ae8cb26e4f76fddc5fe41ba3110cd850b7927a4e726ca1/cloarks/b-r007r/peaks.c) · Processed red candidate baseline on B.

Use the linked snapshots as comparison points. Inspect the selected paths in separate worktrees, then wrap only the needed interface in a new experiment directory. Never merge a whole deployment branch just to obtain a routine. Record resolved commits, runtime versions, upstream notices, input digest, configuration and random seed in the run manifest. If a revision is unavailable, report the gap before selecting a replacement.

## Bench protocol

Take two calibrated cameras with matched capture times and a stationary pose. Reserve one pose and several emitters before fitting. Fit only the board tilt, with fixed extrinsics. Replay a synthetic single-diode displacement as a negative control. Repeat with the two hip hypotheses in separate runs.

**Evidence contract.** Identify the observer, session, sequence, acquisition clock and uncertainty, coordinate frame, units, calibration revision and source type. Separate command, prediction, simulation and measurement. A missing sample is unknown. Keep private traces and room imagery local. Publish a synthetic fixture or cleared, minimized derivative. Start with read-only replay. This document does not commission devices or activate telemetry.

### Worked check with illustrative inputs

Use a pinhole camera with focal length 800 px and a point 2 m down the optical axis. Translating the point 5 mm to camera right should move its projection 2 px right. Rotating the board instead changes the displacement with lever arm. If every lamp shifts equally, inspect the origin before fitting tilt.

## What the visitor should see

- **Two rays meet a moving body.** Sight lines from two cameras converge on the chest. The offset between the gold mounting point and the teal estimate is enlarged for inspection.
- **Chest offset.** A mounting error shifts several projected lights together. A misplaced diode shifts only one.

Draw both rays, their closest approach and the joint frame. Connect the predicted point to the estimate. The 20× enlargement affects only the drawing. Plot held-out pixel error against tilt and expose the signed residual per camera. Mark nearly parallel rays as depth unresolved.

## Decision rule

Report median and p95 reprojection error in pixels, triangulation angle, mount uncertainty in mm and count admitted. Require recovery of the injected tilt within the predeclared calibration uncertainty and improved held-out error in both views. A better training fit alone fails. A common image shift also warrants an extrinsics check.

Predeclare tolerances from instrument resolution or fixture truth before scoring. Keep the unmodified baseline, a failed case and a held-out case. Report sample counts and exclusions. If evidence is insufficient, preserve the uncertainty and identify the next discriminating observation.

## Handoff and restart

mount-fit.csv · pose, link, emitter, camera, hypothesis, dx_px, dy_px, depth_valid. Send the visibility mask to 09 and the fitted frame with covariance to 08. Ask for a physical measurement between clearly identified mounting holes.

Store the proposed artifact with its manifest and a replay command under a new run ID. A future maintainer should first reproduce the negative control, then compare baseline and variant on identical inputs. Update the displayed conclusion only when a receipt points to the supporting run. Until then both canvases remain illustrative.
