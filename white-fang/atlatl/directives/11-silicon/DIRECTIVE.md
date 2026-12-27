# 11 · Before the Photograph

> How little information can leave a camera and still describe the light?

**White Fang / ATLATL** · OpenIPC · 2026-12-26  
**Page** `/atlatl/11.html` · **Stage** research directive, static illustration · **Decision** The smallest useful optical message

[All directives](../README.md) · [Plate source](../../plates.txt) · [Canvas source](../../art.js) · [Page generator](../../build.py)

## The experiment we would offer

How far can the detector reduce transmitted bytes without confusing a clipped emitter with a bright reflection or red insulation?

**Lab inheritance.** R029 · Quantitative attention separates spatial bins, exposure and time. R026 pairs illumination conditions and identifies natural indicators. The newer White Fang decision supersedes earlier onboard history proposals. Publish only the latest timestamped marker set from each camera. Aggregate, associate and retain history on the workstation.

**Question for OpenIPC** — At which processing stage can a small camera discard pixels without losing emitter identity?

This is an independent invitation. The guest’s axes describe our reading of the project. They imply neither endorsement nor a commitment to participate.

## Two coordinate systems

| Vitra basis | Guest basis | Vitra weight | Guest weight |
|---|---|---:|---:|
| Perception · acquire evidence | Embedded imaging | 3 | 3 |
| Representation · explain it | hardware portability | 2 | 2 |
| Agency · choose the next action | camera autonomy | 1 | 1 |

The lab direction is **(3, 2, 1)** and the guest direction is **(3, 2, 1)**, in the respective column orders above. Each triple is an editorial priority sketch from 0 (peripheral) to 3 (central). Normalize each by its own Euclidean norm for display. The two orthogonal bases are local conventions. Rows indicate order only. A dot product across them has no meaning without a shared embedding. No measured principal angle is claimed.

## Reuse plan

- [OpenIPC/firmware · master](https://github.com/OpenIPC/firmware/tree/master) · [reviewed tree](https://github.com/OpenIPC/firmware/tree/185899b854da5de2c3fb4bfcb89b7ed55698ac70)
- Revision `185899b854da5de2c3fb4bfcb89b7ed55698ac70` · [entry point](https://github.com/OpenIPC/firmware/blob/185899b854da5de2c3fb4bfcb89b7ed55698ac70/Makefile)
- [Root terms](https://github.com/OpenIPC/firmware/blob/185899b854da5de2c3fb4bfcb89b7ed55698ac70/LICENSE) · MIT at repository root, individual packages vary. Preserve applicable notices. Check asset, data and dependency terms separately before redistribution.

Use the OpenIPC firmware Makefile and Buildroot external-tree layout as a portability reference. Compile the PONY peaks.c baseline for desktop replay first. Only build an optional package for an independently supported target with the appropriate SDK. The repository does not establish Cloarks compatibility. No firmware flashing or privileged access is part of this poster.

### PONY dependencies

- [cloarks-b-r007r](https://github.com/Vitra-Lumenhart/PONY/tree/cloarks-b-r007r) · [cloarks/b-r007r/peaks.c at 753d5445de](https://github.com/Vitra-Lumenhart/PONY/blob/753d5445de98237ba4ae8cb26e4f76fddc5fe41ba3110cd850b7927a4e726ca1/cloarks/b-r007r/peaks.c) · Processed red candidate baseline on B.
- [cloarks-a-rag-qualification-01](https://github.com/Vitra-Lumenhart/PONY/tree/cloarks-a-rag-qualification-01) · [cloarks/qualification/rag.py at ab1ad40d0b](https://github.com/Vitra-Lumenhart/PONY/blob/ab1ad40d0b92c1b6d36105c78f561e47c61866b9d8d4d970fd6283be1101b203/cloarks/qualification/rag.py) · Historical A color comparator only.
- [main](https://github.com/Vitra-Lumenhart/PONY/tree/main) · [habitat/README.md at 4e0406791c](https://github.com/Vitra-Lumenhart/PONY/blob/4e0406791c8cd8ad6146e2a4f26f597b6450471204fff56d9a6ed15632d887b5/habitat/README.md) · Habitat acquisition, pose and storage roles.

Use the linked snapshots as comparison points. Inspect the selected paths in separate worktrees, then wrap only the needed interface in a new experiment directory. Never merge a whole deployment branch just to obtain a routine. Record resolved commits, runtime versions, upstream notices, input digest, configuration and random seed in the run manifest. If a revision is unavailable, report the gap before selecting a replacement.

## Bench protocol

Use B first and leave A as the control. Compare one white core with a red halo, two neighboring lights, red wire, cushion, reflection and an empty scene. Fit thresholds on one lighting condition. Test on a held-out condition. Count connected emitters, not local maxima. Preserve G1 and G2 separately if verified Bayer data exists. Report unknown for clipped color with no usable halo. Extend to green and then amber independently.

**Evidence contract.** Identify the observer, session, sequence, acquisition clock and uncertainty, coordinate frame, units, calibration revision and source type. Separate command, prediction, simulation and measurement. A missing sample is unknown. Keep private traces and room imagery local. Publish a synthetic fixture or cleared, minimized derivative. Start with read-only replay. This document does not commission devices or activate telemetry.

### Worked check with illustrative inputs

For a 960 × 540 upright raster, pixel indices (179, 469) map by pixel centers to (179.5/960, 469.5/540). Inject two local maxima inside one labeled halo, then repeat with two labeled emitters at similar spacing. A fixed merge radius can fix the first and break the second. Publish both scores.

## What the visitor should see

- **From a luminous core to a single point.** A magnified mosaic surrounds a clipped core. A rolling neighborhood separates the red halo from the background. Only the latest marker leaves the camera.
- **Where history begins.** The camera supplies position and capture time. The workstation owns association across time, replay and the light field.

Trace mosaic, local background, excess color, component membership, centroid and single outbound packet. Label synthetic Bayer, processed JPEG and verified raw separately. Show the workstation timeline downstream. Ignore previous three-frame camera storage provisions. No local database or SD history dependency.

## Decision rule

Score precision, recall, split and merge rates, normalized centroid error, bytes per sample and p95 processing time. A white-clipped LED with a colored halo must yield one candidate in the controlled fixture and the wire and cushion none. A failure stays visible. An RGB code of 26 is not a photon count. Do not infer emission solely from color.

Predeclare tolerances from instrument resolution or fixture truth before scoring. Keep the unmodified baseline, a failed case and a held-out case. Report sample counts and exclusions. If evidence is insufficient, preserve the uncertainty and identify the next discriminating observation.

## Handoff and restart

markers.jsonl · workstation log of one packet per capture with observer, session, sequence, timestamp, clock, dimensions, points and validity. Each point carries class and normalized u,v from the top left. Distinguish valid empty from unavailable. Send 09 the duplicate cases and 12 the measured compression tradeoff.

Store the proposed artifact with its manifest and a replay command under a new run ID. A future maintainer should first reproduce the negative control, then compare baseline and variant on identical inputs. Update the displayed conclusion only when a receipt points to the supporting run. Until then both canvases remain illustrative.
