# 08 · Which Way Is Down?

> How does an animal recover its orientation after losing sight of the room?

**White Fang / ATLATL** · x-io Technologies · 2026-12-26  
**Page** `/atlatl/08.html` · **Stage** research directive, static illustration · **Decision** Intermittent optical correction of attitude

[All directives](../README.md) · [Plate source](../../plates.txt) · [Canvas source](../../art.js) · [Page generator](../../build.py)

## The experiment we would offer

Can an independent LED pose reduce heading drift without destabilizing gravity alignment or double-counting an optical prior?

**Lab inheritance.** R024 separates the first inertial reading from an inferred body pose. R028 asks how reconstruction uncertainty propagates. Habitat already supplies a stationary prelude followed by a 30-degree integration test. Use that small test before the one-minute optical blackout.

**Question for x-io Technologies** — How much optical evidence is needed to correct a drifting heading?

This is an independent invitation. The guest’s axes describe our reading of the project. They imply neither endorsement nor a commitment to participate.

## Two coordinate systems

| Vitra basis | Guest basis | Vitra weight | Guest weight |
|---|---|---:|---:|
| Perception · acquire evidence | Inertial measurement | 2 | 1 |
| Representation · explain it | orientation estimation | 3 | 3 |
| Agency · choose the next action | drift management | 1 | 2 |

The lab direction is **(2, 3, 1)** and the guest direction is **(1, 3, 2)**, in the respective column orders above. Each triple is an editorial priority sketch from 0 (peripheral) to 3 (central). Normalize each by its own Euclidean norm for display. The two orthogonal bases are local conventions. Rows indicate order only. A dot product across them has no meaning without a shared embedding. No measured principal angle is claimed.

## Reuse plan

- [xioTechnologies/Fusion · main](https://github.com/xioTechnologies/Fusion/tree/main) · [reviewed tree](https://github.com/xioTechnologies/Fusion/tree/1c688c3e924e22b3173c4475b334a9f2cf48f551)
- Revision `1c688c3e924e22b3173c4475b334a9f2cf48f551` · [entry point](https://github.com/xioTechnologies/Fusion/blob/1c688c3e924e22b3173c4475b334a9f2cf48f551/Fusion/FusionAhrs.h)
- [Root terms](https://github.com/xioTechnologies/Fusion/blob/1c688c3e924e22b3173c4475b334a9f2cf48f551/LICENSE.md) · MIT. Preserve applicable notices. Check asset, data and dependency terms separately before redistribution.

Use the pinned x-io Fusion C implementation and Fusion/FusionAhrs.h. Compare its no-magnetometer path with Habitat’s imufusion replay. Verify the exact binding version, update signature and time-step convention before comparing outputs. Keep the optical correction in a separate estimator so the original Fusion output stays reproducible.

### PONY dependencies

- [main](https://github.com/Vitra-Lumenhart/PONY/tree/main) · [habitat/README.md at 4e0406791c](https://github.com/Vitra-Lumenhart/PONY/blob/4e0406791c8cd8ad6146e2a4f26f597b6450471204fff56d9a6ed15632d887b5/habitat/README.md) · Habitat acquisition, pose and storage roles.
- [blender-dev](https://github.com/Vitra-Lumenhart/PONY/tree/blender-dev) · [optics/r005/observed_rays.py at 7775c949b5](https://github.com/Vitra-Lumenhart/PONY/blob/7775c949b535e3cd87a81d3a1505755da6a94d5a89171db9672fcce0ce62b931/optics/r005/observed_rays.py) · Calibrated rays, distortion and closest approach.

Use the linked snapshots as comparison points. Inspect the selected paths in separate worktrees, then wrap only the needed interface in a new experiment directory. Never merge a whole deployment branch just to obtain a routine. Record resolved commits, runtime versions, upstream notices, input digest, configuration and random seed in the run manifest. If a revision is unavailable, report the gap before selecting a replacement.

## Bench protocol

Document body-to-IMU axes, handedness, quaternion order and units. Convert gyro and acceleration to the selected API convention. Replay an injected constant bias, a 60 s optical gap and a reacquisition. Compare gyro integration, unmodified Fusion and Fusion plus an independent optical innovation weighted by uncertainty. Reject ambiguous constellations.

**Evidence contract.** Identify the observer, session, sequence, acquisition clock and uncertainty, coordinate frame, units, calibration revision and source type. Separate command, prediction, simulation and measurement. A missing sample is unknown. Keep private traces and room imagery local. Publish a synthetic fixture or cleared, minimized derivative. Start with read-only replay. This document does not commission devices or activate telemetry.

### Worked check with illustrative inputs

Inject +0.5°/s yaw bias for 60 s with the body level and bias estimation disabled in the integration control. Expect about 30° uncompensated heading error. The fused result may differ. Use twice arccos of the clamped absolute dot product of unit quaternions for the rotation error.

## What the visitor should see

- **Three frames and one vertical.** The body, inertial estimate and room share an origin. Gold marks angular drift during a gap in vision. The vertical remains the gravity reference.
- **A minute without sight.** A gravity vector constrains tilt. Heading can drift until an independently registered observation supplies another direction.

Render a common vertical and three frames. Draw the rotation difference as the shortest arc, invariant to quaternion sign. Shade missing optics. Separate yaw from tilt. An accelerometer alone cannot observe absolute heading.

## Decision rule

Score angular RMS, yaw drift per minute, reacquisition time and largest correction jump against withheld orientation truth. Identity and sign-flipped quaternions must agree. Gravity-only segments must never claim heading recovery. Count rejected updates.

Predeclare tolerances from instrument resolution or fixture truth before scoring. Keep the unmodified baseline, a failed case and a held-out case. Report sample counts and exclusions. If evidence is insufficient, preserve the uncertainty and identify the next discriminating observation.

## Handoff and restart

attitude-replay.csv · t_ns, dt_s, gyro, accel, q_reference, q_fusion, q_corrected, visibility, reason. Pass pose uncertainty to 10. Ask for a replay that isolates gain sensitivity from clock error.

Store the proposed artifact with its manifest and a replay command under a new run ID. A future maintainer should first reproduce the negative control, then compare baseline and variant on identical inputs. Update the displayed conclusion only when a receipt points to the supporting run. Until then both canvases remain illustrative.
