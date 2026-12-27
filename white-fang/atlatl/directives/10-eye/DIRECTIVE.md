# 10 · The Eye Inside the Animal

> What changes when the observer moves with the animal?

**White Fang / ATLATL** · Raspberry Pi · Picamera2 · 2026-12-26  
**Page** `/atlatl/10.html` · **Stage** research directive, static illustration · **Decision** A calibrated moving observer

[All directives](../README.md) · [Plate source](../../plates.txt) · [Canvas source](../../art.js) · [Page generator](../../build.py)

## The experiment we would offer

Can the animal predict the brightness at a direction that has left its field of view and explain which evidence justified the prediction?

**Lab inheritance.** R030 · Three observers and a 4π wrapper. Preserve the centimeter acquisition address while aggregating an initial 10 cm field. Use nine real spherical harmonic coefficients per channel for a smooth background only where supported, plus sparse peaks. R029 separates measurement scale from spatial bins.

**Question for Raspberry Pi · Picamera2** — Which camera settings must accompany an observation for it to remain comparable?

This is an independent invitation. The guest’s axes describe our reading of the project. They imply neither endorsement nor a commitment to participate.

## Two coordinate systems

| Vitra basis | Guest basis | Vitra weight | Guest weight |
|---|---|---:|---:|
| Perception · acquire evidence | Sensor acquisition | 2 | 3 |
| Representation · explain it | camera configuration | 3 | 2 |
| Agency · choose the next action | imaging pipelines | 1 | 1 |

The lab direction is **(2, 3, 1)** and the guest direction is **(3, 2, 1)**, in the respective column orders above. Each triple is an editorial priority sketch from 0 (peripheral) to 3 (central). Normalize each by its own Euclidean norm for display. The two orthogonal bases are local conventions. Rows indicate order only. A dot product across them has no meaning without a shared embedding. No measured principal angle is claimed.

## Reuse plan

- [raspberrypi/picamera2 · main](https://github.com/raspberrypi/picamera2/tree/main) · [reviewed tree](https://github.com/raspberrypi/picamera2/tree/ae3f32ff8c80417f51d7e041dfbc1a71f9ee43d6)
- Revision `ae3f32ff8c80417f51d7e041dfbc1a71f9ee43d6` · [entry point](https://github.com/raspberrypi/picamera2/blob/ae3f32ff8c80417f51d7e041dfbc1a71f9ee43d6/picamera2/picamera2.py)
- [Root terms](https://github.com/raspberrypi/picamera2/blob/ae3f32ff8c80417f51d7e041dfbc1a71f9ee43d6/LICENSE) · BSD 2-Clause. Preserve applicable notices. Check asset, data and dependency terms separately before redistribution.

Use Picamera2’s request interface in picamera2/picamera2.py. Pair the image and metadata from the same completed request and release it promptly. Feed an original adapter into Habitat’s camera-center and direction representation. An onboard camera is optional. Use a labeled replay until its presence and timing are verified.

### PONY dependencies

- [main](https://github.com/Vitra-Lumenhart/PONY/tree/main) · [habitat/README.md at 4e0406791c](https://github.com/Vitra-Lumenhart/PONY/blob/4e0406791c8cd8ad6146e2a4f26f597b6450471204fff56d9a6ed15632d887b5/habitat/README.md) · Habitat acquisition, pose and storage roles.
- [blender-dev](https://github.com/Vitra-Lumenhart/PONY/tree/blender-dev) · [optics/r005/observed_rays.py at 7775c949b5](https://github.com/Vitra-Lumenhart/PONY/blob/7775c949b535e3cd87a81d3a1505755da6a94d5a89171db9672fcce0ce62b931/optics/r005/observed_rays.py) · Calibrated rays, distortion and closest approach.

Use the linked snapshots as comparison points. Inspect the selected paths in separate worktrees, then wrap only the needed interface in a new experiment directory. Never merge a whole deployment branch just to obtain a routine. Record resolved commits, runtime versions, upstream notices, input digest, configuration and random seed in the run manifest. If a revision is unavailable, report the gap before selecting a replacement.

## Bench protocol

Register head-to-camera extrinsics, intrinsics and crop. Perform a look away and return with fixed exposure, then repeat under automatic gain. Store position at exposure and ray direction. Do not populate voxels along the ray. Freeze the return prediction before capture. Compare against last observation and a directionless mean. Suppress unsupported harmonic fits.

**Evidence contract.** Identify the observer, session, sequence, acquisition clock and uncertainty, coordinate frame, units, calibration revision and source type. Separate command, prediction, simulation and measurement. A missing sample is unknown. Keep private traces and room imagery local. Publish a synthetic fixture or cleared, minimized derivative. Start with read-only replay. This document does not commission devices or activate telemetry.

### Worked check with illustrative inputs

At a fixed optical center, collect 144 rays from one camera request. Expect one origin address and 144 directional samples before filtering. Move across a centimeter boundary within the same coarse cell. Preserve both fine origins even if the 10 cm background estimate merges their evidence.

## What the visitor should see

- **A room seen from head height.** The converging floor lines belong to the imagined onboard lens. The inset locates that lens in the room. Gold bounds a predicted patch of light.
- **Outside the field of view.** When the head turns away, the original bearing leaves the image. Its remembered brightness becomes a prediction to test on return.

Show the first-person image beside the observer frustum. Mark seen, remembered and predicted directions distinctly. The inset reports exposure, gain, crop and the observer frame. A predicted image remains explicitly synthetic when the camera is absent.

## Decision rule

Measure held-out luma residual at common exposure, angular error and coverage. Treat processed luma as relative. No radiance units without response calibration. Reject stale frames and unregistered views. Use a stationary dawn sequence to test drift independently of motion.

Predeclare tolerances from instrument resolution or fixture truth before scoring. Keep the unmodified baseline, a failed case and a held-out case. Report sample counts and exclusions. If evidence is insufficient, preserve the uncertainty and identify the next discriminating observation.

## Handoff and restart

return-view.jsonl · capture_id, pose_id, origin_m, unit_ray, exposure_us, gain, image_scale, prediction, residual, support_ids. Give 04 a testable prediction and 12 the cost of evaluating it.

Store the proposed artifact with its manifest and a replay command under a new run ID. A future maintainer should first reproduce the negative control, then compare baseline and variant on identical inputs. Update the displayed conclusion only when a receipt points to the supporting run. Until then both canvases remain illustrative.
