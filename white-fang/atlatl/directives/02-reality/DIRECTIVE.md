# 02 · The Distance Between Worlds

> When does a simulated stride part company with the physical one?

**White Fang / ATLATL** · EvanJayChou · 2026-12-26  
**Page** `/atlatl/02.html` · **Stage** research directive, static illustration · **Decision** The measurable simulation gap

[All directives](../README.md) · [Plate source](../../plates.txt) · [Canvas source](../../art.js) · [Page generator](../../build.py)

## The experiment we would offer

Can one latency parameter estimated during a head turn also explain the timing of a later footfall? A persistent vertical error after time alignment would argue for a different model.

**Lab inheritance.** R025 used rigid proxies to explore the body. The White Fang Learning Oscillator adds a second stroke. Commit a prediction before exposing the next observation. A visually convincing replay alone says nothing about the error in dynamics.

**Question for EvanJayChou** — Which actuator assumption would you change after seeing the toe arrive late?

This is an independent invitation. The guest’s axes describe our reading of the project. They imply neither endorsement nor a commitment to participate.

## Two coordinate systems

| Vitra basis | Guest basis | Vitra weight | Guest weight |
|---|---|---:|---:|
| Perception · acquire evidence | Actuator dynamics | 1 | 2 |
| Representation · explain it | learned locomotion | 3 | 1 |
| Agency · choose the next action | sim-to-real transfer | 3 | 3 |

The lab direction is **(1, 3, 3)** and the guest direction is **(2, 1, 3)**, in the respective column orders above. Each triple is an editorial priority sketch from 0 (peripheral) to 3 (central). Normalize each by its own Euclidean norm for display. The two orthogonal bases are local conventions. Rows indicate order only. A dot product across them has no meaning without a shared embedding. No measured principal angle is claimed.

## Reuse plan

- [EvanJayChou/pidog_rl_policy · main](https://github.com/EvanJayChou/pidog_rl_policy/tree/main) · [reviewed tree](https://github.com/EvanJayChou/pidog_rl_policy/tree/34393784694df4bfc2077aeb8464fe21dbe3b9b6)
- Revision `34393784694df4bfc2077aeb8464fe21dbe3b9b6` · [entry point](https://github.com/EvanJayChou/pidog_rl_policy/blob/34393784694df4bfc2077aeb8464fe21dbe3b9b6/isaac/pidog_env.py)
- No reuse grant verified in the reviewed root files. Reference only until permission or applicable terms are recorded. Do not copy code, model assets or weights into PONY.

Review isaac/pidog_env.py at the pinned revision, especially the physics and control steps used by the servo model. Request a contributor-generated export of action times, joint targets, link transforms and contact flags. Until reuse terms are clear, consume an authorized trace through an original PONY reader. Use Habitat neck kinematics and Blender rays for an executable independent baseline. Keep policy weights and simulator assets out of this tree.

### PONY dependencies

- [blender-dev](https://github.com/Vitra-Lumenhart/PONY/tree/blender-dev) · [optics/r005/observed_rays.py at 7775c949b5](https://github.com/Vitra-Lumenhart/PONY/blob/7775c949b535e3cd87a81d3a1505755da6a94d5a89171db9672fcce0ce62b931/optics/r005/observed_rays.py) · Calibrated rays, distortion and closest approach.
- [main](https://github.com/Vitra-Lumenhart/PONY/tree/main) · [habitat/README.md at 4e0406791c](https://github.com/Vitra-Lumenhart/PONY/blob/4e0406791c8cd8ad6146e2a4f26f597b6450471204fff56d9a6ed15632d887b5/habitat/README.md) · Habitat acquisition, pose and storage roles.

Use the linked snapshots as comparison points. Inspect the selected paths in separate worktrees, then wrap only the needed interface in a new experiment directory. Never merge a whole deployment branch just to obtain a routine. Record resolved commits, runtime versions, upstream notices, input digest, configuration and random seed in the run manifest. If a revision is unavailable, report the gap before selecting a replacement.

## Bench protocol

Start with a recorded neutral–yaw–return and a synthetic delay of two control ticks. Map joint names and signs explicitly. Estimate clock offset with a shared event independent of the motion. Fit delay on the outward leg, freeze it, score the return, then test a separate gait cycle if observed. Keep occluded feet missing.

**Evidence contract.** Identify the observer, session, sequence, acquisition clock and uncertainty, coordinate frame, units, calibration revision and source type. Separate command, prediction, simulation and measurement. A missing sample is unknown. Keep private traces and room imagery local. Publish a synthetic fixture or cleared, minimized derivative. Start with read-only replay. This document does not commission devices or activate telemetry.

### Worked check with illustrative inputs

At the reviewed physics step of 1/200 s and decimation 10, a control step spans 50 ms. Insert two control steps of delay, or 100 ms. A fit near 10 ms has probably confused physics and action clocks. Recompute both intervals if the environment changes.

## What the visitor should see

- **One command, two footfalls.** Read from left to right. The gold body reaches its planned stance while the teal foreleg lags. The foot traces share a floor and a time origin.
- **Phase lag.** A horizontal separation suggests delay. A change in height suggests a different range of motion.

Lock both floors to the same scale. A scrub position selects one command, both poses and a difference-only trace. Distinguish a measured LED track from a toe reconstructed by the model. Shade clock uncertainty around each contact.

## Decision rule

Report absolute timing error in ms and held-out image error in pixels separately. Recover the injected delay within one sampling interval. Reject a transfer claim if the held-out phase worsens or clock uncertainty can explain the effect. Compare damper changes only after delay is identifiable.

Predeclare tolerances from instrument resolution or fixture truth before scoring. Keep the unmodified baseline, a failed case and a held-out case. Report sample counts and exclusions. If evidence is insufficient, preserve the uncertainty and identify the next discriminating observation.

## Handoff and restart

phase-gap.csv · action_id, t_command, t_sim, t_observed, link, phase_error_ms, residual_px, visibility. Give 03 the alignment and uncertainty. Ask the upstream author which timing convention the trace uses.

Store the proposed artifact with its manifest and a replay command under a new run ID. A future maintainer should first reproduce the negative control, then compare baseline and variant on identical inputs. Update the displayed conclusion only when a receipt points to the supporting run. Until then both canvases remain illustrative.
