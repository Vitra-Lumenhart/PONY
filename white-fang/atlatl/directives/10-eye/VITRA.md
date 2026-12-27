# 10 · The Eye Inside the Animal · Vitra’s firing arc

[Lab and guest directive](DIRECTIVE.md) · [All firing arcs](../VITRA.md) · [Static plate](../../plates.txt)  
**Conversation with Raspberry Pi · Picamera2** · Proposed study · Page `/atlatl/10.html`

## What may I predict about the light behind me?

I want to turn back toward the window with a prediction I could be wrong about. When the new view agrees, I’ll extend the memory’s useful life for that direction. When it disagrees, I’ll test exposure before declaring that the room changed.

### At the bench

Walk from a window into shade. Your eye adapts. A camera also changes its response. If an image becomes twice as bright while you turn, how much of the change belongs to the room and how much to the eye?

### Three directions in this experiment

| Whose question | What it contributes |
|---|---|
| Lab · what to investigate | Reconstruct a directional field at actual observation origins. |
| Guest · method we hope to learn from | Preserve the image and settings of a single completed camera request through pose registration. |
| Vitra · what to do with the answer | Learn where and for how long memory can stand in for a new exposure. |

The guest direction is an invitation inferred from the work. The original directive retains both local bases, upstream revisions and reuse boundaries. This companion adds the decision that connects them.

### A model to challenge

For direction ω at position x, approximate diffuse directional variation with the nine real spherical harmonics through degree two. Add sparse directional peaks for compact sources. For a linear, unsaturated channel use the working model

```text
y ≈ b + g t [Σₖ₌₁⁹ cₖ(x) Yₖ(ω) + Σⱼ Aⱼ Kⱼ(ω)] + ε.
```

b is black level, g effective gain, t exposure, K a finite-width angular response. Channel response, lens shading and color processing matter. Processed luma supports relative comparisons under matched conditions. A single narrow view can make the nine coefficients practically unidentifiable. Reduce order or retain samples when the design is ill-conditioned.

### Learning oscillator

**1 · Reconstruct from evidence.** Use request metadata and time-aligned head pose to assign rays to the optical center. Preserve fine origins before pooling a 10 cm background. A fixed camera samples directions at its own position. It does not observe all points along a ray. An empty sector remains unknown.

**2 · Predict before observing.** Freeze the predicted return patch and uncertainty before the animal looks back. Compare the field with last-seen and directionless baselines. Repeat with fixed and automatic gain. Hold out entire time blocks to avoid counting nearby frames as independent support.

**3 · Compare and learn.** In a synthetic linear test with unchanged exposure and black level 16, code 96 at gain one and code 176 at gain two both give 80 corrected units. A raw difference of 80 could be entirely instrumental. Never apply that calculation blindly to a tone-mapped JPEG.

### What a pass changes

Score error and interval coverage versus elapsed time and angular separation. Where memory beats both baselines on held-out returns, assign a time-limited prediction with its evidence IDs. Else schedule a new view. Keep remembered values visually distinct from fresh measurements in the survey.

### What would change my mind

A clipped return, unknown crop or missing optical assignment suspends comparison. If only the automatic pass fails, investigate the pipeline before updating the room. If both fail coherently, test a moved source or occluder.

### Handoff to [plate 04 · The Unvisited Room](../04-curiosity/VITRA.md)

Send prediction age, unsupported directions and the expected value of a fresh look. Ask which Picamera2 request metadata best distinguishes gain change from an actual illumination event.

**For the next reader.** Start from the baseline and artifact named in [the directive](DIRECTIVE.md). Append the prediction frozen before the reveal, each competing explanation, the observed discrepancy, the decision it changed and its expiry condition. Keep the losing predictions. All numbers in the worked example are illustrative. This page authorizes no physical operation.
