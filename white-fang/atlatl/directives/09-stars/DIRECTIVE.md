# 09 · A Constellation Without a Name

> Can a robot identify its pose from the lights it already carries?

**White Fang / ATLATL** · AprilRobotics · 2026-12-26  
**Page** `/atlatl/09.html` · **Stage** research directive, static illustration · **Decision** Constellation geometry with uncertain identities

[All directives](../README.md) · [Plate source](../../plates.txt) · [Canvas source](../../art.js) · [Page generator](../../build.py)

## The experiment we would offer

When does adding one known geometric reference eliminate a pose ambiguity that extra colored detections leave untouched?

**Lab inheritance.** R026 counts candidate emitter sites, controllable channels and visible projections separately. The RAG overlay can place several circles on one source. R028 treats identification and reconstruction as distinct inverse problems. One physical source must not earn several independent votes.

**Question for AprilRobotics** — When does a natural constellation need one deliberately placed marker?

This is an independent invitation. The guest’s axes describe our reading of the project. They imply neither endorsement nor a commitment to participate.

## Two coordinate systems

| Vitra basis | Guest basis | Vitra weight | Guest weight |
|---|---|---:|---:|
| Perception · acquire evidence | Fiducial identity | 3 | 1 |
| Representation · explain it | projective geometry | 3 | 2 |
| Agency · choose the next action | pose estimation | 1 | 3 |

The lab direction is **(3, 3, 1)** and the guest direction is **(1, 2, 3)**, in the respective column orders above. Each triple is an editorial priority sketch from 0 (peripheral) to 3 (central). Normalize each by its own Euclidean norm for display. The two orthogonal bases are local conventions. Rows indicate order only. A dot product across them has no meaning without a shared embedding. No measured principal angle is claimed.

## Reuse plan

- [AprilRobotics/apriltag · master](https://github.com/AprilRobotics/apriltag/tree/master) · [reviewed tree](https://github.com/AprilRobotics/apriltag/tree/8948f956fe271014948eeb87f7f9bbc25646fd0a)
- Revision `8948f956fe271014948eeb87f7f9bbc25646fd0a` · [entry point](https://github.com/AprilRobotics/apriltag/blob/8948f956fe271014948eeb87f7f9bbc25646fd0a/apriltag_pose.h)
- [Root terms](https://github.com/AprilRobotics/apriltag/blob/8948f956fe271014948eeb87f7f9bbc25646fd0a/LICENSE.md) · BSD 2-Clause. Preserve applicable notices. Check asset, data and dependency terms separately before redistribution.

Use AprilTag’s detector and estimate_tag_pose from apriltag_pose.h on a real, dimensioned tag fixture with measured intrinsics. Verify corner convention and camera axes. The drawn square is schematic and cannot serve as a calibration target. Create a separate PONY matcher with gated color classes and projected link positions.

### PONY dependencies

- [blender-dev](https://github.com/Vitra-Lumenhart/PONY/tree/blender-dev) · [optics/r005/observed_rays.py at 7775c949b5](https://github.com/Vitra-Lumenhart/PONY/blob/7775c949b535e3cd87a81d3a1505755da6a94d5a89171db9672fcce0ce62b931/optics/r005/observed_rays.py) · Calibrated rays, distortion and closest approach.
- [cloarks-b-r007r](https://github.com/Vitra-Lumenhart/PONY/tree/cloarks-b-r007r) · [cloarks/b-r007r/peaks.c at 753d5445de](https://github.com/Vitra-Lumenhart/PONY/blob/753d5445de98237ba4ae8cb26e4f76fddc5fe41ba3110cd850b7927a4e726ca1/cloarks/b-r007r/peaks.c) · Processed red candidate baseline on B.
- [main](https://github.com/Vitra-Lumenhart/PONY/tree/main) · [habitat/README.md at 4e0406791c](https://github.com/Vitra-Lumenhart/PONY/blob/4e0406791c8cd8ad6146e2a4f26f597b6450471204fff56d9a6ed15632d887b5/habitat/README.md) · Habitat acquisition, pose and storage roles.

Use the linked snapshots as comparison points. Inspect the selected paths in separate worktrees, then wrap only the needed interface in a new experiment directory. Never merge a whole deployment branch just to obtain a routine. Record resolved commits, runtime versions, upstream notices, input digest, configuration and random seed in the run manifest. If a revision is unavailable, report the gap before selecting a replacement.

## Bench protocol

Begin with a synthetic symmetric constellation and two competing poses. Cluster repeated peaks before assignment. Hide one lamp, all greens, an amber pair and one view in separate trials. Add a reflected duplicate. Freeze camera parameters. Compare tag only, lights only and combined estimates. Hold out an independent survey for evaluating the combined estimate.

**Evidence contract.** Identify the observer, session, sequence, acquisition clock and uncertainty, coordinate frame, units, calibration revision and source type. Separate command, prediction, simulation and measurement. A missing sample is unknown. Keep private traces and room imagery local. Publish a synthetic fixture or cleared, minimized derivative. Start with read-only replay. This document does not commission devices or activate telemetry.

### Worked check with illustrative inputs

Give four indistinguishable coplanar lights the corners of a square and an observer on the normal. Four quarter-turn labelings are equivalent. Add an identifiable off-axis fifth point. A center point would leave the rotational symmetry intact. Count equivalent labelings separately from other pose ambiguities.

## What the visitor should see

- **Which constellation fits?.** The square provides a deliberate geometric reference. On the right, several matches between lights and model points compete to explain one pose.
- **Surviving poses.** A new point only helps when its position distinguishes the remaining hypotheses. Symmetry can leave two answers.

Show each correspondence and the reason for rejection. Keep multiple poses until geometry separates them. Plot count of admissible hypotheses against observed independent emitters, distinguishing extra points from extra constraints.

## Decision rule

Report translation error in mm, rotation in degrees, false identity rate, reprojection residual and unresolved fraction. The symmetric fixture must retain ambiguity. Reject negative-depth fits. Never score a tag-aided estimate using the same tag as its sole truth.

Predeclare tolerances from instrument resolution or fixture truth before scoring. Keep the unmodified baseline, a failed case and a held-out case. Report sample counts and exclusions. If evidence is insufficient, preserve the uncertainty and identify the next discriminating observation.

## Handoff and restart

pose-hypotheses.jsonl · frame, candidate_pose, correspondence_ids, inliers, cost, ambiguity, reference_method. Return a minimal ambiguous constellation to 01 and a validity flag to 08.

Store the proposed artifact with its manifest and a replay command under a new run ID. A future maintainer should first reproduce the negative control, then compare baseline and variant on identical inputs. Update the displayed conclusion only when a receipt points to the supporting run. Until then both canvases remain illustrative.
