# 06 · A Thousand Nerves · Vitra’s firing arc

[Lab and guest directive](DIRECTIVE.md) · [All firing arcs](../VITRA.md) · [Static plate](../../plates.txt)  
**Conversation with luxlike** · Proposed study · Page `/atlatl/06.html`

## When did the room change, and who can say so?

I want three viewers to agree on where one echo landed, even when they receive it at different times. Once they can, I’ll let that event update the map once. If its clock is uncertain, I’ll keep it available for replay without placing it.

### At the bench

Imagine pausing a phone video while a robot turns its head. A range reading that arrives during the pause may describe the direction the animal faced a moment earlier. Listening to every message is easy. Putting it back into the right moment is the work.

### Three directions in this experiment

| Whose question | What it contributes |
|---|---|
| Lab · what to investigate | Associate each event with a pose at acquisition. |
| Guest · method we hope to learn from | Preserve the meaning of a driver observation through ROS, a bridge and independent clients. |
| Vitra · what to do with the answer | Minimize confidently misplaced events while retaining useful late evidence. |

The guest direction is an invitation inferred from the work. The original directive retains both local bases, upstream revisions and reuse boundaries. This companion adds the decision that connects them.

### A model to challenge

Map device clock t to lab time by T = a t + b over a bounded interval. Estimate drift a and offset b separately per boot. For planar motion with range r, bearing θ and angular speed ω, the timing contribution to transverse error is approximately

```text
σ_perp ≈ r |ω| σ_time.
```

Add range, extrinsic and pose uncertainty in the endpoint calculation. A sequence number orders events in its own session. It cannot establish the clock offset. Never infer one-way delay from unsynchronized clocks alone.

### Learning oscillator

**1 · Reconstruct from evidence.** Reconstruct a wall from an immutable echo trace under three delivery schedules. Preserve the original event ID through every hop. Interpolate pose only between sufficiently close valid samples. Compare an arrival-time baseline to the clock-corrected fit.

**2 · Predict before observing.** Project the reconstructed wall into a later sweep in the opposite direction. Before revealing its ranges, predict the sign of the arrival-time bias. Changing the direction of travel should reverse that artifact even though the wall stays put.

**3 · Compare and learn.** At 2 m and 60°/s, a 50 ms timing uncertainty contributes about 10.5 cm of transverse uncertainty. A desired 2 cm timing contribution would require roughly 9.5 ms or better under the same motion. A one-centimeter voxel address does not guarantee centimeter accuracy.

### What a pass changes

Require consistent endpoints within declared uncertainty across consumers and one assimilation per event despite retries. Report map error, lateness and drops together. Derive a maximum admissible timing uncertainty from the current speed and range. Use that budget to decide whether to place, defer or retain only for replay.

### What would change my mind

A counter reset starts a new session. When a wall still bends under reversal, revisit mounting transforms and range outliers. If pose is only commanded, show a predicted endpoint and keep it out of physical reference truth.

### Handoff to [plate 08 · Which Way Is Down?](../08-gravity/VITRA.md)

Give attitude replay a time interval and a rejection reason with every sample. Ask the driver maintainer which clock and frame survive a bridge round trip.

**For the next reader.** Start from the baseline and artifact named in [the directive](DIRECTIVE.md). Append the prediction frozen before the reveal, each competing explanation, the observed discrepancy, the decision it changed and its expiry condition. Keep the losing predictions. All numbers in the worked example are illustrative. This page authorizes no physical operation.
