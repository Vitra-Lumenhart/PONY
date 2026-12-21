# R003 — electronics and native gait

Status: planned; no new CAD or animation assets are represented as complete.

Preserve R002 and Joel's MIT geometry. Add independently hideable Raspberry Pi 4B and Robot HAT V5 collections, parented to base_link. Use meters internally, +X forward, +Y left, +Z up. Register mounting holes and connector stack against physical measurements; do not infer verified fit from visual appearance.

## Sources and gates

- Raspberry Pi mechanical reference: https://pip.raspberrypi.com/categories/545-raspberry-pi-4-model-b . Acquire dimensionally accurate CAD and verify redistribution license before vendoring.
- Robot HAT: https://docs.sunfounder.com/projects/pidog/en/latest/hardware/cpn_robot_hat.html . Locate exact V5 CAD and verify redistribution rights; otherwise document an independently measured reconstruction as such.
- Native gait: https://github.com/sunfounder/pidog . Pin source revision, inspect license and walking implementation; extract trajectories without executing hardware drivers.

## Animation

Map SDK servo indices, signs, zero offsets and units to the twelve URDF bones. Local Y is the rotation axis. Preserve source timing and test joint limits; report any mismatch rather than silently clipping. Distinguish commanded gait from measured motion. Generate a looping forward-walk action with stationary root initially; root translation requires a separate validated model.

## Acceptance

1. Record source URLs, revisions, hashes, licenses and modifications.
2. Validate board dimensions, mounting alignment and collision clearance; label unmeasured placements.
3. Validate SDK trajectory mapping and keyframe timing, with no hardware access.
4. Build separate PONY_Joel_Reference_R003.blend; retain R002 unchanged.
5. Verify opening and playback on Gram; record results before marking complete.
