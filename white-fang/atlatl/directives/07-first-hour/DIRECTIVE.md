# 07 · The First Hour of Life

> What can a newly assembled animal discover about its own construction?

**White Fang / ATLATL** · SunFounder · 2026-12-26  
**Page** `/atlatl/07.html` · **Stage** research directive, static illustration · **Decision** Every kit as a reproducible instrument

[All directives](../README.md) · [Plate source](../../plates.txt) · [Canvas source](../../art.js) · [Page generator](../../build.py)

## The experiment we would offer

Can a first-time owner distinguish a missing sensor, a clipped channel and a working sensor on the wrong input without guessing what the board contains?

**Lab inheritance.** Commissioning C00–C09 distinguishes mechanical zero from commanded zero. R024 records the first sensation and movement as separate evidence. R029 gives the learner five verbs. Discover, resolve, plan, execute and learn. Apply that cycle to each component.

**Question for SunFounder** — Could two owners compare assemblies using the same short sequence of tests?

This is an independent invitation. The guest’s axes describe our reading of the project. They imply neither endorsement nor a commitment to participate.

## Two coordinate systems

| Vitra basis | Guest basis | Vitra weight | Guest weight |
|---|---|---:|---:|
| Perception · acquire evidence | Accessible hardware | 3 | 2 |
| Representation · explain it | reproducible assembly | 1 | 3 |
| Agency · choose the next action | educational experimentation | 3 | 2 |

The lab direction is **(3, 1, 3)** and the guest direction is **(2, 3, 2)**, in the respective column orders above. Each triple is an editorial priority sketch from 0 (peripheral) to 3 (central). Normalize each by its own Euclidean norm for display. The two orthogonal bases are local conventions. Rows indicate order only. A dot product across them has no meaning without a shared embedding. No measured principal angle is claimed.

## Reuse plan

- [sunfounder/pidog · main](https://github.com/sunfounder/pidog/tree/main) · [reviewed tree](https://github.com/sunfounder/pidog/tree/cee4bff0874641143c1dad101a40ba88897a4c20)
- Revision `cee4bff0874641143c1dad101a40ba88897a4c20` · [entry point](https://github.com/sunfounder/pidog/blob/cee4bff0874641143c1dad101a40ba88897a4c20/pidog/pidog.py)
- [Root terms](https://github.com/sunfounder/pidog/blob/cee4bff0874641143c1dad101a40ba88897a4c20/LICENSE) · GPL v2 text. Preserve applicable notices. Check asset, data and dependency terms separately before redistribution. Record the distribution boundary and fulfill applicable source and notice obligations for any distributed derivative.

Inspect the SunFounder pidog/pidog.py initialization and sensor interfaces against the installed hardware revision. Route reads through the existing owner. Capture a versioned capability manifest with Habitat inventory.py. For the offline lesson supply recorded responses behind an adapter that cannot initialize the robot.

### PONY dependencies

- [main](https://github.com/Vitra-Lumenhart/PONY/tree/main) · [habitat/README.md at 4e0406791c](https://github.com/Vitra-Lumenhart/PONY/blob/4e0406791c8cd8ad6146e2a4f26f597b6450471204fff56d9a6ed15632d887b5/habitat/README.md) · Habitat acquisition, pose and storage roles.
- [pony/little-wonder-r072](https://github.com/Vitra-Lumenhart/PONY/tree/pony/little-wonder-r072) · [src/pony/timecode.py at 56b30dc65f](https://github.com/Vitra-Lumenhart/PONY/blob/56b30dc65fee188bd6f868ae5c62d63d2dc14d5e114482330e07165e795ffa03/src/pony/timecode.py) · Offline timecode fixtures for distinguishing repeated observations.

Use the linked snapshots as comparison points. Inspect the selected paths in separate worktrees, then wrap only the needed interface in a new experiment directory. Never merge a whole deployment branch just to obtain a routine. Record resolved commits, runtime versions, upstream notices, input digest, configuration and random seed in the run manifest. If a revision is unavailable, report the gap before selecting a replacement.

## Bench protocol

Build five fixtures for missing device, present but silent, high rail, swapped label and valid response. Change one known stimulus at a time, repeat from baseline and reverse the stimulus. Separate external camera brightness, onboard light sensors and raw ADC counts. A channel resting near full scale has no established optical identity. Distinguish the direction processor from raw microphone channels.

**Evidence contract.** Identify the observer, session, sequence, acquisition clock and uncertainty, coordinate frame, units, calibration revision and source type. Separate command, prediction, simulation and measurement. A missing sample is unknown. Keep private traces and room imagery local. Publish a synthetic fixture or cleared, minimized derivative. Start with read-only replay. This document does not commission devices or activate telemetry.

### Worked check with illustrative inputs

A 12-bit input reads 4095 before, during and after illumination. The converter reported readings. The optical test remains inconclusive. A neighboring channel with a reversible change is a candidate, pending a second independent stimulus. Never promote the constant input merely because it is bright.

## What the visitor should see

- **An exploded commissioning bench.** The sensor head, controller, chassis and feet share a mounting axis. Each leader identifies a separate physical test. Open circles still need evidence.
- **Evidence by subsystem.** A responding controller establishes communication. Only a known stimulus can establish what a channel measures.

Allow each exploded component to advance through presence, communication, plausible data, stimulus response and independent verification. Label the failed stage with the next discriminating test. Keep raw counts, board revision and uncertainty visible.

## Decision rule

Score correct diagnostic class and false passes. No missing, swapped or clipped fixture may reach verified. Require repeatability before assigning a sensor. For a later physical run begin with inventory and preserve the independent neutral and joint-response gates.

Predeclare tolerances from instrument resolution or fixture truth before scoring. Keep the unmodified baseline, a failed case and a held-out case. Report sample counts and exclusions. If evidence is insufficient, preserve the uncertainty and identify the next discriminating observation.

## Handoff and restart

commissioning.json · board_revision, capability, input, stimulus, samples, expected_sign, stage, failure_code, next_test. Supply 04 with a validity mask and 10 with verified camera capabilities. Invite another owner to reproduce one failure locally.

Store the proposed artifact with its manifest and a replay command under a new run ID. A future maintainer should first reproduce the negative control, then compare baseline and variant on identical inputs. Update the displayed conclusion only when a receipt points to the supporting run. Until then both canvases remain illustrative.
