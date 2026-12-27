# 03 · The Cost of Looking

> Which gait lets an animal learn the most on its way across a room?

**White Fang / ATLATL** · dmd0822 · 2026-12-26  
**Page** `/atlatl/03.html` · **Stage** research directive, static illustration · **Decision** Useful observations per movement

[All directives](../README.md) · [Plate source](../../plates.txt) · [Canvas source](../../art.js) · [Page generator](../../build.py)

## The experiment we would offer

Does adding a visibility reward uncover a gait that covers more directions per step at comparable speed and stability?

**Lab inheritance.** R028 · Christmas Research Seeds treats rhythm as an integration experiment. R029 · Foundation Crosswalk budgets acquisition. A stride is both a mechanical event and an opportunity to collect light. The optical center moves with the sensor.

**Question for dmd0822** — Would a reward for stable observation produce a different stride?

This is an independent invitation. The guest’s axes describe our reading of the project. They imply neither endorsement nor a commitment to participate.

## Two coordinate systems

| Vitra basis | Guest basis | Vitra weight | Guest weight |
|---|---|---:|---:|
| Perception · acquire evidence | Gait parameterization | 1 | 1 |
| Representation · explain it | stability and performance | 1 | 2 |
| Agency · choose the next action | reward optimization | 3 | 3 |

The lab direction is **(1, 1, 3)** and the guest direction is **(1, 2, 3)**, in the respective column orders above. Each triple is an editorial priority sketch from 0 (peripheral) to 3 (central). Normalize each by its own Euclidean norm for display. The two orthogonal bases are local conventions. Rows indicate order only. A dot product across them has no meaning without a shared embedding. No measured principal angle is claimed.

## Reuse plan

- [dmd0822/ml-pidog-gate_tuning · main](https://github.com/dmd0822/ml-pidog-gate_tuning/tree/main) · [reviewed tree](https://github.com/dmd0822/ml-pidog-gate_tuning/tree/0f10f2c686083392de2c853bc058a7fda4d60457)
- Revision `0f10f2c686083392de2c853bc058a7fda4d60457` · [entry point](https://github.com/dmd0822/ml-pidog-gate_tuning/blob/0f10f2c686083392de2c853bc058a7fda4d60457/pidog_rl/env.py)
- [Root terms](https://github.com/dmd0822/ml-pidog-gate_tuning/blob/0f10f2c686083392de2c853bc058a7fda4d60457/LICENSE) · MIT. Preserve applicable notices. Check asset, data and dependency terms separately before redistribution.

Use pidog_rl/env.py in its simulation configuration. Wrap the rollout externally and keep the original reward as a control. Use pidog_rl/train.py to reproduce its baseline with fixed seeds and checkpoint IDs. Feed exported poses through the PONY visibility model. If a stub omits pose, label a separate prescribed-pose experiment and do not attribute it to the policy.

### PONY dependencies

- [main](https://github.com/Vitra-Lumenhart/PONY/tree/main) · [habitat/README.md at 4e0406791c](https://github.com/Vitra-Lumenhart/PONY/blob/4e0406791c8cd8ad6146e2a4f26f597b6450471204fff56d9a6ed15632d887b5/habitat/README.md) · Habitat acquisition, pose and storage roles.
- [blender-dev](https://github.com/Vitra-Lumenhart/PONY/tree/blender-dev) · [optics/r005/observed_rays.py at 7775c949b5](https://github.com/Vitra-Lumenhart/PONY/blob/7775c949b535e3cd87a81d3a1505755da6a94d5a89171db9672fcce0ce62b931/optics/r005/observed_rays.py) · Calibrated rays, distortion and closest approach.

Use the linked snapshots as comparison points. Inspect the selected paths in separate worktrees, then wrap only the needed interface in a new experiment directory. Never merge a whole deployment branch just to obtain a routine. Record resolved commits, runtime versions, upstream notices, input digest, configuration and random seed in the run manifest. If a revision is unavailable, report the gap before selecting a replacement.

## Bench protocol

Replay speed, stability and coverage policies against identical scenes, exposure schedules and step budgets. First score without retraining. Then train one variant with a bonus for the first usable observation of each direction. Hold out a second room. Reject repeated frames and charge missed steps.

**Evidence contract.** Identify the observer, session, sequence, acquisition clock and uncertainty, coordinate frame, units, calibration revision and source type. Separate command, prediction, simulation and measurement. A missing sample is unknown. Keep private traces and room imagery local. Publish a synthetic fixture or cleared, minimized derivative. Start with read-only replay. This document does not commission devices or activate telemetry.

### Worked check with illustrative inputs

A ten-step log visits 18 qualified sectors while another visits 15 in eight steps. The first covers more sectors and the second earns 1.875 rather than 1.8 per step. Display both denominators before deciding which gait wins.

## What the visitor should see

- **Three walks through the same light.** Each lane uses the same viewing budget. Small footprints show effort. Filled tiles show viewpoints that produced a usable observation.
- **Useful views per step.** The fastest walker can miss the side walls. Compare the coverage left by each policy after the same number of steps.

Footprints record cost. Lit tiles represent distinct, qualified viewpoints. The side chart divides valid new directions by actual steps. Keep the lanes temporally aligned and expose failures. A second analysis can plot the Pareto frontier at matched distance.

## Decision rule

Report coverage per step, speed, roll RMS, dropped observations and variability across seeds. A stationary high-frame-rate replay must gain no additional coverage after saturation. Require a held-out advantage within predeclared speed and wobble bands. Reserve joules for runs with power measurements.

Predeclare tolerances from instrument resolution or fixture truth before scoring. Keep the unmodified baseline, a failed case and a held-out case. Report sample counts and exclusions. If evidence is insufficient, preserve the uncertainty and identify the next discriminating observation.

## Handoff and restart

gait-frontier.csv · seed, policy, room, steps, distance_m, distinct_bins, roll_rms_deg, valid_fraction. Pass a measured motion-cost table to 04. Invite a critique of reward hacking when the animal slows down.

Store the proposed artifact with its manifest and a replay command under a new run ID. A future maintainer should first reproduce the negative control, then compare baseline and variant on identical inputs. Update the displayed conclusion only when a receipt points to the supporting run. Until then both canvases remain illustrative.
