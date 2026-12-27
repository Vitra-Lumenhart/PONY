# 04 · The Unvisited Room

> What makes an animal turn its head when nobody asks it to?

**White Fang / ATLATL** · seven-lynx · HoundMind · 2026-12-26  
**Page** `/atlatl/04.html` · **Stage** research directive, static illustration · **Decision** Curiosity from incomplete observations

[All directives](../README.md) · [Plate source](../../plates.txt) · [Canvas source](../../art.js) · [Page generator](../../build.py)

## The experiment we would offer

Can an animal learn where daylight is entering before it moves, then choose one head turn that tests its most uncertain prediction?

**Lab inheritance.** R030 · A 4π wrapper around each voxel allows a memory query, a rendering or a physical look to compete. Its dawn trial begins with the chassis asleep. R029 makes each observation spend a finite budget. Treat 72 azimuth sectors as a slice through a directional field.

**Question for seven-lynx · HoundMind** — What evidence should interrupt a methodical sweep?

This is an independent invitation. The guest’s axes describe our reading of the project. They imply neither endorsement nor a commitment to participate.

## Two coordinate systems

| Vitra basis | Guest basis | Vitra weight | Guest weight |
|---|---|---:|---:|
| Perception · acquire evidence | Environmental sensing | 3 | 2 |
| Representation · explain it | behavioral organization | 1 | 1 |
| Agency · choose the next action | autonomous navigation | 3 | 3 |

The lab direction is **(3, 1, 3)** and the guest direction is **(2, 1, 3)**, in the respective column orders above. Each triple is an editorial priority sketch from 0 (peripheral) to 3 (central). Normalize each by its own Euclidean norm for display. The two orthogonal bases are local conventions. Rows indicate order only. A dot product across them has no meaning without a shared embedding. No measured principal angle is claimed.

## Reuse plan

- [seven-lynx/HoundMind · main](https://github.com/seven-lynx/HoundMind/tree/main) · [reviewed tree](https://github.com/seven-lynx/HoundMind/tree/350b1911d87bd1418311347c4115c772cff7302a)
- Revision `350b1911d87bd1418311347c4115c772cff7302a` · [entry point](https://github.com/seven-lynx/HoundMind/blob/350b1911d87bd1418311347c4115c772cff7302a/docs/TOOLS.md)
- [Root terms](https://github.com/seven-lynx/HoundMind/blob/350b1911d87bd1418311347c4115c772cff7302a/LICENSE) · GPL v3 text. Preserve applicable notices. Check asset, data and dependency terms separately before redistribution. Record the distribution boundary and fulfill applicable source and notice obligations for any distributed derivative.

Use the HoundMind replay_decisions workflow described in docs/TOOLS.md and its calibration conventions in docs/CALIBRATION.md. Translate authorized decision records into action candidates. The reviewed HoundMind release requires hardware for operation. Run the counterfactual policy comparison inside PONY, keeping HoundMind hardware initialization out of the offline runner.

### PONY dependencies

- [main](https://github.com/Vitra-Lumenhart/PONY/tree/main) · [habitat/README.md at 4e0406791c](https://github.com/Vitra-Lumenhart/PONY/blob/4e0406791c8cd8ad6146e2a4f26f597b6450471204fff56d9a6ed15632d887b5/habitat/README.md) · Habitat acquisition, pose and storage roles.
- [pony/little-wonder-r072](https://github.com/Vitra-Lumenhart/PONY/tree/pony/little-wonder-r072) · [src/pony/timecode.py at 56b30dc65f](https://github.com/Vitra-Lumenhart/PONY/blob/56b30dc65fee188bd6f868ae5c62d63d2dc14d5e114482330e07165e795ffa03/src/pony/timecode.py) · Offline timecode fixtures for distinguishing repeated observations.

Use the linked snapshots as comparison points. Inspect the selected paths in separate worktrees, then wrap only the needed interface in a new experiment directory. Never merge a whole deployment branch just to obtain a routine. Record resolved commits, runtime versions, upstream notices, input digest, configuration and random seed in the run manifest. If a revision is unavailable, report the gap before selecting a replacement.

## Bench protocol

Start with a dark unknown map. Ingest staggered external views with source tags. Never substitute a camera half for a missing paired light sensor. Rank feasible actions by expected uncertainty reduction plus weighted novelty and unexplained residual, minus cost. Include wait, memory lookup and render. Freeze scores before revealing the next sample. Compare sweep, surprise and low-cost strategies at equal travel.

**Evidence contract.** Identify the observer, session, sequence, acquisition clock and uncertainty, coordinate frame, units, calibration revision and source type. Separate command, prediction, simulation and measurement. A missing sample is unknown. Keep private traces and room imagery local. Publish a synthetic fixture or cleared, minimized derivative. Start with read-only replay. This document does not commission devices or activate telemetry.

### Worked check with illustrative inputs

Use dimensionless utility U = gain + 0.5 novelty + 0.5 residual − cost. A look with (0.4, 0.6, 0.2, 0.3) scores 0.5. A render with (0.35, 0.2, 0.4, 0.05) scores 0.6. It wins this round, but its synthetic output cannot fill an observed sector. Log the weights with the decision.

## What the visitor should see

- **Seventy-two directions to consider.** Read outward from the dog. Light, echoes, age and uncertainty surround the current heading. The longest violet sector marks an imagined look into a gap.
- **Reasons to turn.** Compare novelty, surprise and the cost of moving. The brightest direction need not teach the animal the most.

The five rings show measured or commanded heading with its status, light, valid echoes, age and expected value. Keep unknown sectors hollow. Show the winning and runner-up score terms. An unreachable sector cannot win a head-only choice.

## Decision rule

Measure held-out prediction error, newly resolved sectors per degree, and elapsed time to a supported dawn bearing. With all sensors missing, no sector may fill. Randomize one replay in time to expose future leakage. Call a score information gain in bits only with a defined probability model.

Predeclare tolerances from instrument resolution or fixture truth before scoring. Keep the unmodified baseline, a failed case and a held-out case. Report sample counts and exclusions. If evidence is insufficient, preserve the uncertainty and identify the next discriminating observation.

## Handoff and restart

look-ledger.jsonl · state_id, action, feasible, novelty, expected_gain, cost, predicted_value, observed_value, reason. Give 05 the evidence retained after the body sleeps and 12 the cost of rendering instead of moving.

Store the proposed artifact with its manifest and a replay command under a new run ID. A future maintainer should first reproduce the negative control, then compare baseline and variant on identical inputs. Update the displayed conclusion only when a receipt points to the supporting run. Until then both canvases remain illustrative.
