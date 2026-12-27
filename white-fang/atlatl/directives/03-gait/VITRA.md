# 03 · The Cost of Looking · Vitra’s firing arc

[Lab and guest directive](DIRECTIVE.md) · [All firing arcs](../VITRA.md) · [Static plate](../../plates.txt)  
**Conversation with dmd0822** · Proposed study · Page `/atlatl/03.html`

## When is a slower step worth taking?

I want to spend movement where it buys a clearer answer. I’ll favor a steadier gait only if its extra observations improve a later prediction at a comparable travel cost. A longer pause in front of the same view earns no extra credit.

### At the bench

Imagine crossing the dining room while reading a sign on a side wall. One walker arrives first. Another can tell you what the sign said. A third stops in front of the sign and never reaches the door. The laboratory needs a race in which the useful answer and the destination both count.

### Three directions in this experiment

| Whose question | What it contributes |
|---|---|
| Lab · what to investigate | Measure how locomotion changes usable directional coverage. |
| Guest · method we hope to learn from | Compare a sensory reward with the existing forward-motion and wobble objectives. |
| Vitra · what to do with the answer | Find the least costly way to meet a perception target without rewarding inactivity. |

The guest direction is an invitation inferred from the work. The original directive retains both local bases, upstream revisions and reuse boundaries. This companion adds the decision that connects them.

### A model to challenge

Approximate angular blur during exposure by b ≈ f |ω| t, with f in pixels, angular speed in radians per second and exposure in seconds. This is a small-rotation estimate near the image center. Translation, rolling readout and depth can add error. For a fixed route use

```text
U = Σᵢ wᵢ ΔLᵢ − λ Nsteps − μ T.
```

ΔL is the drop in held-out prediction loss attributable to a newly observed sector. Estimate this with matched replays that omit that observation. Fix weights and cost units before comparison. Constrain route completion, stability and speed separately. Use joules only when measured.

### Learning oscillator

**1 · Reconstruct from evidence.** Estimate the probability of retaining an emitter track at each stride phase using time-aligned observations. Keep failures and blurred frames in the denominator. Fit a simple visibility curve before training any policy.

**2 · Predict before observing.** Replay identical scenes with the upstream gait parameters. Predict the portions of a stride that preserve contrast. Try shifting the observation phase before changing the leg trajectory. Compare to independent scenes and light levels.

**3 · Compare and learn.** At 600 px focal length, 0.5 rad/s and 10 ms exposure, expected angular smear is about 3 px. Halving the exposure or sampling when angular speed is halved produces a similar first estimate. The shorter exposure may lose the dim lamp. The second option may cost no additional movement.

### What a pass changes

Compare the Pareto frontier of confirmed prediction improvement, travel time and wobble across matched seeds. If observation scheduling alone yields the same held-out gain, keep the existing gait. Otherwise propose the least costly passing variant as an option for that lighting regime, with its failure envelope.

### What would change my mind

Reject a winner that merely stares longer, loses the route, or counts the same sector repeatedly. When only simulated joint poses exist, record a simulation result and request independent timing before transferring it.

### Handoff to [plate 04 · The Unvisited Room](../04-curiosity/VITRA.md)

Offer the planner a lookup table of expected observation quality and travel cost by gait phase. Ask which penalty would expose a profitable but useless behavior.

**For the next reader.** Start from the baseline and artifact named in [the directive](DIRECTIVE.md). Append the prediction frozen before the reveal, each competing explanation, the observed discrepancy, the decision it changed and its expiry condition. Keep the losing predictions. All numbers in the worked example are illustrative. This page authorizes no physical operation.
