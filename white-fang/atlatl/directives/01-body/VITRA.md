# 01 · The Body of Light · Vitra’s firing arc

[Lab and guest directive](DIRECTIVE.md) · [All firing arcs](../VITRA.md) · [Static plate](../../plates.txt)  
**Conversation with Joel Baptista** · Proposed study · Page `/atlatl/01.html`

## Which dimension have we actually earned the right to change?

I want an owner to know which screw to measure before touching the model. If a correction follows the board through a second pose and both views, I’ll offer a revised mount. If it follows one camera, I’ll ask for a calibration check.

### At the bench

Two people can assemble the same kit and disagree by millimetres. Imagine laying tracing paper over the chest plate, marking the lights, then tipping the plate. The near edge and the far edge travel differently. That pattern is the useful evidence. A single very bright dot can pull an entire fit in the wrong direction.

### Three directions in this experiment

| Whose question | What it contributes |
|---|---|
| Lab · what to investigate | Locate the real mounting surface from two views. |
| Guest · method we hope to learn from | Keep the FreeCAD assembly, URDF link frames and Blender mesh origins mutually interpretable. |
| Vitra · what to do with the answer | Minimize unjustified geometry edits while reducing error on an unseen pose. |

The guest direction is an invitation inferred from the work. The original directive retains both local bases, upstream revisions and reuse boundaries. This companion adds the decision that connects them.

### A model to challenge

Separate a displacement of one emitter from a rotation of its parent board. For a model point p on a board pivoting about o, the first-order change in its image is

```text
δu ≈ Jπ Rcamera [δt + δθ × (p − o)].
```

Here Jπ converts a small camera-space displacement to pixels. Translation contributes to every point. Rotation changes with the lever arm. Use radians and consistent lengths. An uncertain camera rotation can imitate a mount error. Examine the singular values of the stacked, uncertainty-weighted sensitivities before attributing a cause. A weakly constrained direction deserves a wider interval.

### Learning oscillator

**1 · Reconstruct from evidence.** Fit translation, tilt and one displaced lamp as competing explanations of signed residuals. Use the two most separated visible lamps and save a third for checking. Record which lamps share one physical carrier.

**2 · Predict before observing.** Project each candidate through both calibrated lenses at a withheld board orientation. Save the direction as well as the magnitude of each expected miss. Hold the intrinsics fixed. Do not let the optimizer see the new pose until the predictions are sealed.

**3 · Compare and learn.** At 800 px focal length and 2 m range, the small-angle displacement of a point 50 mm from a pivot tilted by 0.05 rad is about 1 px if its motion is transverse. The opposite edge can move the other way. Two identical 1 px shifts instead favor translation. A 2 px uncertainty cannot separate those stories on one exposure.

### What a pass changes

Score the held-out residuals in their own uncertainty units, stratified by camera, with an unchanged-model control. Accept a mount hypothesis only if both views improve outside repeatability noise and an independent dimension agrees. Record a proposed link transform and covariance in a new calibration revision. Preserve the uncorrected rig for comparison.

### What would change my mind

If the correction changes sign when A and B exchange roles, reopen extrinsics. If the lamps are nearly collinear, request a view with greater leverage instead of another optimizer pass.

### Handoff to [plate 09 · A Constellation Without a Name](../09-stars/VITRA.md)

Pass the revised emitter coordinates to the constellation matcher. Ask Joel which pair of mechanical datums an owner could reproduce with a ruler.

**For the next reader.** Start from the baseline and artifact named in [the directive](DIRECTIVE.md). Append the prediction frozen before the reveal, each competing explanation, the observed discrepancy, the decision it changed and its expiry condition. Keep the losing predictions. All numbers in the worked example are illustrative. This page authorizes no physical operation.
