# 12 · Where Thought Happens

> Where should the next observation be processed?

**White Fang / ATLATL** · Himanshu Arora · 2026-12-26  
**Page** `/atlatl/12.html` · **Stage** research directive, static illustration · **Decision** Scheduling observations by scientific value

[All directives](../README.md) · [Plate source](../../plates.txt) · [Canvas source](../../art.js) · [Page generator](../../build.py)

## The experiment we would offer

When does reusing a nearby directional field answer the next question sooner than transferring a fresh image to a faster processor?

**Lab inheritance.** R029 · Crosswalk and R028 · computation require numerical agreement and a portable benchmark. R030 supplies the first workload. Predict the direction of dawn while the animal sleeps. A cheaper calculation is useful only if its result arrives in time and remains interpretable.

**Question for Himanshu Arora** — When does moving the computation cost less than moving the observation?

This is an independent invitation. The guest’s axes describe our reading of the project. They imply neither endorsement nor a commitment to participate.

## Two coordinate systems

| Vitra basis | Guest basis | Vitra weight | Guest weight |
|---|---|---:|---:|
| Perception · acquire evidence | Distributed systems | 1 | 1 |
| Representation · explain it | resource allocation | 3 | 3 |
| Agency · choose the next action | consistency and caching | 2 | 2 |

The lab direction is **(1, 3, 2)** and the guest direction is **(1, 3, 2)**, in the respective column orders above. Each triple is an editorial priority sketch from 0 (peripheral) to 3 (central). Normalize each by its own Euclidean norm for display. The two orthogonal bases are local conventions. Rows indicate order only. A dot product across them has no meaning without a shared embedding. No measured principal angle is claimed.

## Reuse plan

- [arorahiman87/system-design-notes · main](https://github.com/arorahiman87/system-design-notes/tree/main) · [reviewed tree](https://github.com/arorahiman87/system-design-notes/tree/b0a9db62f727731aaa1ebb102b5bb6e388013f03)
- Revision `b0a9db62f727731aaa1ebb102b5bb6e388013f03`
- No reuse grant verified in the reviewed root files. Reference only until permission or applicable terms are recorded. Do not copy code, model assets or weights into PONY.
- Executable substrate · [NumPy main](https://github.com/numpy/numpy/tree/fdcb378fee5e3fabda5791a37b7dd5cb9859d9d3) at `fdcb378fee5e3fabda5791a37b7dd5cb9859d9d3` ([terms](https://github.com/numpy/numpy/blob/fdcb378fee5e3fabda5791a37b7dd5cb9859d9d3/LICENSE.txt)). Lock the actual installed release separately.

Treat the recipient’s system-design repository as a design reference. Its reviewed head includes a media automation diagram. No runnable scheduler is assumed. Implement a small original scheduler against PONY Habitat and a pinned NumPy reference. Keep optional accelerated implementations separately selectable. Use content versions and observer pose in the cache key.

### PONY dependencies

- [main](https://github.com/Vitra-Lumenhart/PONY/tree/main) · [habitat/README.md at 4e0406791c](https://github.com/Vitra-Lumenhart/PONY/blob/4e0406791c8cd8ad6146e2a4f26f597b6450471204fff56d9a6ed15632d887b5/habitat/README.md) · Habitat acquisition, pose and storage roles.
- [blender-dev](https://github.com/Vitra-Lumenhart/PONY/tree/blender-dev) · [optics/r005/observed_rays.py at 7775c949b5](https://github.com/Vitra-Lumenhart/PONY/blob/7775c949b535e3cd87a81d3a1505755da6a94d5a89171db9672fcce0ce62b931/optics/r005/observed_rays.py) · Calibrated rays, distortion and closest approach.
- [cloarks-b-r007r](https://github.com/Vitra-Lumenhart/PONY/tree/cloarks-b-r007r) · [cloarks/b-r007r/peaks.c at 753d5445de](https://github.com/Vitra-Lumenhart/PONY/blob/753d5445de98237ba4ae8cb26e4f76fddc5fe41ba3110cd850b7927a4e726ca1/cloarks/b-r007r/peaks.c) · Processed red candidate baseline on B.

Use the linked snapshots as comparison points. Inspect the selected paths in separate worktrees, then wrap only the needed interface in a new experiment directory. Never merge a whole deployment branch just to obtain a routine. Record resolved commits, runtime versions, upstream notices, input digest, configuration and random seed in the run manifest. If a revision is unavailable, report the gap before selecting a replacement.

## Bench protocol

Replay identical markers and staggered light maps. Compare local, earliest finish, locality, energy-aware and adaptive placement. Split latency into acquisition, queue, transfer, compute and reconciliation. Compare cold and warm caches. Remove a simulated node, reassign shards with consistent hashing and inject a late update for an older field version.

**Evidence contract.** Identify the observer, session, sequence, acquisition clock and uncertainty, coordinate frame, units, calibration revision and source type. Separate command, prediction, simulation and measurement. A missing sample is unknown. Keep private traces and room imagery local. Publish a synthetic fixture or cleared, minimized derivative. Start with read-only replay. This document does not commission devices or activate telemetry.

### Worked check with illustrative inputs

A local computation finishes in 18 ms. An accelerator needs 12 ms transfer, 5 ms queue and 4 ms computation. The local route wins 18 to 21. Reusing a valid cache that cuts transfer to 2 ms reverses the result. Change calibration version and require the old cache entry to miss.

## What the visitor should see

- **The cost of crossing the room.** The camera, Pi, CPU and GPU offer different places to compute. Wide paths carry images. Narrow paths carry points. The gold route reuses a cached field.
- **Time until a useful answer.** Transfer, queueing and computation all consume the freshness budget. Compare numerical disagreement before declaring a faster route preferable.

The width of each link encodes bytes. Show task dependencies and the critical path separately. A cached result shows its supporting evidence, version and age. Split CPU and GPU bars into queue, copy and kernel time. Mark an unavailable backend explicitly.

## Decision rule

Report p50 and p95 time to valid answer, stale answers served, cache hits, transferred bytes and maximum absolute and relative error with a near-zero floor. Freeze tolerances before timing. Reject stale overwrites and any parity failure. Return uncertainty in the predicted dawn bearing, not speed alone.

Predeclare tolerances from instrument resolution or fixture truth before scoring. Keep the unmodified baseline, a failed case and a held-out case. Report sample counts and exclusions. If evidence is insufficient, preserve the uncertainty and identify the next discriminating observation.

## Handoff and restart

placement-trace.jsonl · task, input_version, executor, backend_version, cache_key, bytes, timing, reference_error, accepted. Give 04 the measured cost of each candidate action. Ask which coherence guarantee matters when old evidence remains useful.

Store the proposed artifact with its manifest and a replay command under a new run ID. A future maintainer should first reproduce the negative control, then compare baseline and variant on identical inputs. Update the displayed conclusion only when a receipt points to the supporting run. Until then both canvases remain illustrative.
