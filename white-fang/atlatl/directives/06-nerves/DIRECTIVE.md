# 06 · A Thousand Nerves

> Can a distributed animal agree about what just happened?

**White Fang / ATLATL** · luxlike · 2026-12-26  
**Page** `/atlatl/06.html` · **Stage** research directive, static illustration · **Decision** One observation retaining meaning across systems

[All directives](../README.md) · [Plate source](../../plates.txt) · [Canvas source](../../art.js) · [Page generator](../../build.py)

## The experiment we would offer

Can the same range event arrive out of order at three consumers and still land at the same room coordinate?

**Lab inheritance.** R029 · Independent interfaces, shared time. R024 distinguishes motion intent from physical evidence. The working color relay exposed a subtle failure mode. One consumer can show an image while a second consumer has no fresh measurement. Keep each route and clock visible.

**Question for luxlike** — Which timestamp must survive every translation between systems?

This is an independent invitation. The guest’s axes describe our reading of the project. They imply neither endorsement nor a commitment to participate.

## Two coordinate systems

| Vitra basis | Guest basis | Vitra weight | Guest weight |
|---|---|---:|---:|
| Perception · acquire evidence | Hardware abstraction | 2 | 2 |
| Representation · explain it | distributed communication | 3 | 3 |
| Agency · choose the next action | human interfaces | 1 | 1 |

The lab direction is **(2, 3, 1)** and the guest direction is **(2, 3, 1)**, in the respective column orders above. Each triple is an editorial priority sketch from 0 (peripheral) to 3 (central). Normalize each by its own Euclidean norm for display. The two orthogonal bases are local conventions. Rows indicate order only. A dot product across them has no meaning without a shared embedding. No measured principal angle is claimed.

## Reuse plan

- [luxlike/pidog-ros2-guide · main](https://github.com/luxlike/pidog-ros2-guide/tree/main) · [reviewed tree](https://github.com/luxlike/pidog-ros2-guide/tree/29ca2cdbce8dc18f216b75e0ed0bf0707f8e36c8)
- Revision `29ca2cdbce8dc18f216b75e0ed0bf0707f8e36c8` · [entry point](https://github.com/luxlike/pidog-ros2-guide/blob/29ca2cdbce8dc18f216b75e0ed0bf0707f8e36c8/docs/03-driver-node.md)
- [Root terms](https://github.com/luxlike/pidog-ros2-guide/blob/29ca2cdbce8dc18f216b75e0ed0bf0707f8e36c8/LICENSE) · MIT. Preserve applicable notices. Check asset, data and dependency terms separately before redistribution.

Use luxlike’s docs/03-driver-node.md and ws/src/pidog_driver layout to map /imu/data and /joint_states into Habitat. Inspect whether each joint state represents a command or feedback. Add a separate recorded range topic with an explicit sensor transform. Follow the guide’s single hardware-owner pattern. Run ROS replay in a separate namespace without a second driver.

### PONY dependencies

- [main](https://github.com/Vitra-Lumenhart/PONY/tree/main) · [habitat/README.md at 4e0406791c](https://github.com/Vitra-Lumenhart/PONY/blob/4e0406791c8cd8ad6146e2a4f26f597b6450471204fff56d9a6ed15632d887b5/habitat/README.md) · Habitat acquisition, pose and storage roles.
- [cloarks-b-r007r](https://github.com/Vitra-Lumenhart/PONY/tree/cloarks-b-r007r) · [cloarks/b-r007r/peaks.c at 753d5445de](https://github.com/Vitra-Lumenhart/PONY/blob/753d5445de98237ba4ae8cb26e4f76fddc5fe41ba3110cd850b7927a4e726ca1/cloarks/b-r007r/peaks.c) · Processed red candidate baseline on B.

Use the linked snapshots as comparison points. Inspect the selected paths in separate worktrees, then wrap only the needed interface in a new experiment directory. Never merge a whole deployment branch just to obtain a routine. Record resolved commits, runtime versions, upstream notices, input digest, configuration and random seed in the run manifest. If a revision is unavailable, report the gap before selecting a replacement.

## Bench protocol

Place a known wall beside a recorded yaw sweep. Preserve acquisition clock, gateway arrival, frame transform and observation ID. Inject 0, 50 and 200 ms delays, duplicates and one out-of-order return. Compare capture-time interpolation with arrival-time placement. Treat no echo as missing range.

**Evidence contract.** Identify the observer, session, sequence, acquisition clock and uncertainty, coordinate frame, units, calibration revision and source type. Separate command, prediction, simulation and measurement. A missing sample is unknown. Keep private traces and room imagery local. Publish a synthetic fixture or cleared, minimized derivative. Start with read-only replay. This document does not commission devices or activate telemetry.

### Worked check with illustrative inputs

A return at 2 m during a 60°/s yaw sweep arrives 200 ms late. Using arrival yaw rotates the endpoint by 12°. The chord error is 4 sin(6°) ≈ 0.418 m for planar rotation about the sensor. The correctly aligned replay should remove that artificial error.

## What the visitor should see

- **The itinerary of one echo.** Follow the highlighted pulse from the head through the controller and workstation. The subscribers receive copies at different times.
- **Time of flight.** The range belongs to the head pose at capture. Placing it at arrival can rotate an entire wall in the reconstructed room.

Highlight one observation across the sensor, ROS node, workstation and browser. Put time uncertainty on every transfer. The lower panel shows the same event at capture, relay and receipt. Link to both competing wall endpoints.

## Decision rule

Report endpoint error in cm, p95 delivery latency, duplicate count and correspondence loss. Three consumers must agree within transform precision after deduplication. With an unbounded clock offset, suppress cross-device placement. A relay counter cannot establish sensor time.

Predeclare tolerances from instrument resolution or fixture truth before scoring. Keep the unmodified baseline, a failed case and a held-out case. Report sample counts and exclusions. If evidence is insufficient, preserve the uncertainty and identify the next discriminating observation.

## Handoff and restart

event-lineage.jsonl · source, session, seq, t_capture, clock_id, t_receive, frame_id, transform_id, subscriber, valid. Supply 08 with synchronized records and 12 with per-hop timing.

Store the proposed artifact with its manifest and a replay command under a new run ID. A future maintainer should first reproduce the negative control, then compare baseline and variant on identical inputs. Update the displayed conclusion only when a receipt points to the supporting run. Until then both canvases remain illustrative.
