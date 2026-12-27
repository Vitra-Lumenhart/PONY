# 08 · Which Way Is Down? · Vitra’s firing arc

[Lab and guest directive](DIRECTIVE.md) · [All firing arcs](../VITRA.md) · [Static plate](../../plates.txt)  
**Conversation with x-io Technologies** · Proposed study · Page `/atlatl/08.html`

## When should the animal trust its eyes over its inner ear?

I want to know when heading has become too uncertain to place a light. A trusted constellation can restore it. An ambiguous one should leave the map waiting, even if a correction would make the horizon look beautifully level.

### At the bench

Close your eyes and turn slowly in an office chair. You can still feel down. Your estimate of which way the window faces can drift. Open your eyes on two identical lamps and you have a second problem. Which one did you recognize?

### Three directions in this experiment

| Whose question | What it contributes |
|---|---|
| Lab · what to investigate | Keep the directional light field registered while the body moves. |
| Guest · method we hope to learn from | Characterize a fusion estimate under drift, vibration and missing references. |
| Vitra · what to do with the answer | Choose when to accept a correction and how long a bearing remains useful without it. |

The guest direction is an invitation inferred from the work. The original directive retains both local bases, upstream revisions and reuse boundaries. This companion adds the decision that connects them.

### A model to challenge

Write q_prior for the inertial orientation and q_opt for an independent optical orientation. Normalize both. For their smallest disagreement angle use

```text
θ = 2 arccos(clamp(abs(q_prior · q_opt), 0, 1)).
```

Use a signed rotation-vector innovation for correction. The scalar angle alone loses direction. A simple yaw screening model accumulates constant bias as bT and independent integrated gyro noise with variance proportional to T. Gravity primarily constrains tilt. Optical estimates seeded by this same IMU can be correlated and should not be counted twice.

### Learning oscillator

**1 · Reconstruct from evidence.** Estimate stationary bias from the prelude. Run the unchanged Fusion path and an integration control. Reconstruct pose from a subset of lamps without the candidate correction. Keep a second set of landmarks out of both fits. Check handedness, sensor units and the interval used for every step.

**2 · Predict before observing.** Project withheld landmarks under three hypotheses, free drift, valid reacquisition and a false symmetric optical lock. Save each predicted location and interval before reading the remaining lamps. Test a blackout and then a burst of vibration.

**3 · Compare and learn.** A 0.5°/s uncompensated heading bias moves a reference through a 5° sector in 10 s. For a ray starting in the sector center the nearest boundary is only 2.5° away. Even the simple bias model suggests a five-second limit before assigning one hard sector becomes questionable.

### What a pass changes

Compare withheld angular error, coverage and false-lock count. Publish an orientation validity interval for the current motion regime. When uncertainty crosses the angular budget, distribute the observation across plausible bins or defer registration. Accept an optical update only when it improves held-out agreement without a jump to the wrong symmetric pose.

### What would change my mind

If a reacquisition reduces filter residual but moves held-out lamps farther away, restore the last defensible state. Inspect the independent reference, sign convention and shared prior before retuning the fusion gain.

### Handoff to [plate 10 · The Eye Inside the Animal](../10-eye/VITRA.md)

Pass a timestamped orientation distribution and expiry to the onboard-eye experiment. Ask Fusion’s maintainers which bias and rejection settings must accompany a comparable replay.

**For the next reader.** Start from the baseline and artifact named in [the directive](DIRECTIVE.md). Append the prediction frozen before the reveal, each competing explanation, the observed discrepancy, the decision it changed and its expiry condition. Keep the losing predictions. All numbers in the worked example are illustrative. This page authorizes no physical operation.
