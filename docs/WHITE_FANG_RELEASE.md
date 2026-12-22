# PONY — White Fang development and Christmas release

Vitra Lumenhart, LLC · Development branch

The public project integrates three independently useful experiments into a common community-facing release. The default branch remains the current stable PiDog laboratory; this branch is work in progress.

## Workstreams and release gates

| Component | Purpose | Status / required evidence |
|---|---|---|
| White Fang / Blender | Editable first-floor model, articulated PONY optical twin, directional radiometry and evolving light definitions | R001 interior scaffold checked in; geometry and camera estimates are provisional. Integrate rig and marker source, keep measured and simulated channels distinct, and provide a reproducible offline scene. |
| ATLATL gift | Portable CPU-first computational experiments, with optional accelerated implementations | Final reviewed gift not yet accessioned. Verify artifact identity, dependency/license notices, benchmark receipts, offline execution and no private job metadata. |
| CLOARKS liberation SD | Owner-authorized camera experimentation and independent userspace | Package only the qualified release, not private device dumps. Document board/revision compatibility, boot and recovery, storage and recording safeguards, upstream licenses, and tests; do not claim motor qualification or firmware replacement until evidence exists. |
| PONY community | Transport-independent optical, inertial and articulated robot experiments | Keep existing upstream attribution, pinned revisions and public contribution instructions. Demonstrate experiments without hardware before optional real-device tests. |

## Spatial authority

The public interior model is authorized for publication as geometry. The dining-room central recessed light is the semantic origin, Z is up, and all unsurveyed coordinates remain estimates. The model is not a physical safety or navigation map. The PONY optical twin will retain source marker identities and provisional flags; its room pose is not yet established.

The research architecture separates passive observations, candidate geometry and verified calibration. Independent camera motion can interrupt acquisition, so one usable camera must remain sufficient for unregistered sensor observations. No camera power, motion, firmware, lighting or privacy controls are implied by rendering a field.

Keep actual credentials, device identifiers, network configuration, live footage, household event history, private field receipts and executable deployment secrets out of public Git history. Use aliases and synthetic replay fixtures. The public room model is geometry-only.

## Build the interior scaffold

From the repository root with Blender installed:

```sh
blender -b --factory-startup --disable-autoexec --python world/r001/build_known_world.py
```

The script builds the .blend and manifest next to itself. Add `-- --render` to render the optional preview. R001 build verified with Blender 4.3.2; the owner's development host uses Blender 5.2.4.

## December release checkpoints (2026)

- **December 22–23:** establish the Blender branch, integrate the optical reference rig, and qualify the separate release artifacts.
- **December 24:** inspect relevant upstream CPU/GPU optimization work, compare techniques on the same test fixtures, preserve attribution, and adopt only changes with evidence and compatible licenses.
- **December 25:** review release manifest, checksums, test receipts, licenses and recovery documentation; publish approved artifacts and offer specific, useful contributions to adjacent communities. Do not imply upstream endorsement or send indiscriminate promotional messages.

This document describes a target release, not a claim that all pieces are already qualified.
