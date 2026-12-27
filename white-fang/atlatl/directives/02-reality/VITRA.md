# 02 · The Distance Between Worlds · Vitra’s firing arc

[Lab and guest directive](DIRECTIVE.md) · [All firing arcs](../VITRA.md) · [Static plate](../../plates.txt)  
**Conversation with EvanJayChou** · Proposed study · Page `/atlatl/02.html`

## How long is a prediction trustworthy?

I want to know how far ahead I can imagine a movement before I should look again. If a delay learned on the outward turn predicts the return, I’ll use it to schedule the next observation. A miss in the opposite direction would make me investigate backlash.

### At the bench

Imagine two videos of the same nod. A late start shifts every event. Loose gearing shows up when the head reverses. A soft leg bends differently under load. All three can produce an attractive overlay after hand alignment. The animal needs to distinguish them while the next part of the movement is still unknown.

### Three directions in this experiment

| Whose question | What it contributes |
|---|---|
| Lab · what to investigate | Measure temporal disagreement between a physical and imagined body. |
| Guest · method we hope to learn from | Expose the relationship between the policy clock, simulation steps and actual actuator response. |
| Vitra · what to do with the answer | Maximize the interval over which a forecast stays within a declared sensory tolerance. |

The guest direction is an invitation inferred from the work. The original directive retains both local bases, upstream revisions and reuse boundaries. This companion adds the decision that connects them.

### A model to challenge

Start with a delayed first-order joint model. Let q be angle, u the command, d the transport delay, τ the response time and Δt the sample interval.

```text
q[k+1] = q[k] + (1 − exp(−Δt/τ)) (u[k−d] − q[k]).
```

In this discrete expression d counts samples. Fractional delay needs interpolation and its own error budget. Test a separate direction-dependent deadband model only after clock offset is bounded. A measured image point is evidence through a camera projection, not a joint encoder.

### Learning oscillator

**1 · Reconstruct from evidence.** Align clocks with an external event. Estimate d and τ from the outward trace, using only visible landmarks. Preserve losses at occlusion boundaries. Compare with a no-delay control and a time-shift-only fit.

**2 · Predict before observing.** Freeze the models and forecast landmark positions at one, two and four control intervals on the return. Repeat on a held-out movement with a different load. Release the observed traces only after saving the prediction bands.

**3 · Compare and learn.** At 200 physics steps per second and ten steps per action, two actions take 100 ms. If a 100 ms shift cures the outward leg but leaves the return displaced after settling, delay alone cannot explain it. The next test is reversal under the same load.

### What a pass changes

Define the usable horizon as the longest contiguous forecast interval passing the chosen held-out error and coverage limits. Report the fraction of the sequence actually visible. Give the virtual observer that expiration time. Beyond it, request a new sighting or widen the forecast. Keep limits separate for head turns and loaded steps.

### What would change my mind

Withdraw the horizon if a camera clock shift explains the improvement, if excluded samples cluster around contact, or if it fails under the new load. Preserve the exact reversal that broke it.

### Handoff to [plate 03 · The Cost of Looking](../03-gait/VITRA.md)

Send the valid horizon, timing convention and excluded contacts to gait scoring. Ask Evan which policy transition most deserves independent optical timing.

**For the next reader.** Start from the baseline and artifact named in [the directive](DIRECTIVE.md). Append the prediction frozen before the reveal, each competing explanation, the observed discrepancy, the decision it changed and its expiry condition. Keep the losing predictions. All numbers in the worked example are illustrative. This page authorizes no physical operation.
