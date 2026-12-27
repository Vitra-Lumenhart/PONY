# 04 · The Unvisited Room · Vitra’s firing arc

[Lab and guest directive](DIRECTIVE.md) · [All firing arcs](../VITRA.md) · [Static plate](../../plates.txt)  
**Conversation with seven-lynx · HoundMind** · Proposed study · Page `/atlatl/04.html`

## What is worth waking the animal for?

I want to predict where dawn will appear while the chassis sleeps. If a second view can settle the question, I’ll leave the head still. A turn earns its place when competing explanations predict different things there.

### At the bench

Imagine breakfast light crossing a wall. One camera sees a bright patch. Perhaps the sun rose, someone switched on a lamp, or the camera changed its gain. A sweep of all 72 sectors is an expensive first response. A useful first look is the one where those stories diverge.

### Three directions in this experiment

| Whose question | What it contributes |
|---|---|
| Lab · what to investigate | Explore a directional light field with missing sectors. |
| Guest · method we hope to learn from | Make a HoundMind decision reproducible from sensor validity, feasible behaviors and prior state. |
| Vitra · what to do with the answer | Reduce the cost of resolving consequential uncertainty, including the choice to wait. |

The guest direction is an invitation inferred from the work. The original directive retains both local bases, upstream revisions and reuse boundaries. This companion adds the decision that connects them.

### A model to challenge

For each available action a, including a memory query, a render, a scheduled external view or a feasible hypothetical turn, compare

```text
V(a) = min_d E[L(d,H)] − E_y[min_d E[L(d,H) | y,a]] − C(a).
```

H is the explanation, d the eventual decision and y a possible observation. Costs share units with expected loss. This values information that could change a choice. A deterministic render can refine the computation but supplies no new physical evidence. Charge waiting for changes that could occur during the delay.

### Learning oscillator

**1 · Reconstruct from evidence.** Use the previous evening’s map and the first A view to fit daylight, local lamp and gain hypotheses. Keep exposure metadata and timestamps. A missing B view contributes no darkness. A sensor with no assigned input contributes no light.

**2 · Predict before observing.** Predict a B-only region under every hypothesis before opening B. Account for elapsed time and moving clouds. If those predictions overlap, nominate another sector, or wait. Freeze the chosen action and runner-up before replaying the next observation.

**3 · Compare and learn.** Suppose the current expected wrong-choice cost is 1.0. A head turn reduces it to 0.30 at cost 0.40. A scheduled second view reduces it to 0.45 at cost 0.05 including delay. Their net values are 0.30 and 0.50. Waiting wins while that second view is available.

### What a pass changes

Compare decision regret and angular travel with a fixed sweep across held-out mornings. A win becomes an explainable wait-or-look rule with a fallback deadline. Record why the best discarded action lost. Use the existing 72 bins for an azimuth view only. They do not establish full spherical coverage.

### What would change my mind

Cancel the rule if clock uncertainty or a changing cloud can reverse the conclusion. A missing feed should provoke a capability check. An observer cannot grow more certain about the room by repeatedly rendering its own belief.

### Handoff to [plate 05 · The Animal That Remembers](../05-memory/VITRA.md)

Give the memory experiment the last justified belief before sleep, the counterfactual predictions and the evidence needed to reopen them. Ask which event should interrupt a planned wait.

**For the next reader.** Start from the baseline and artifact named in [the directive](DIRECTIVE.md). Append the prediction frozen before the reveal, each competing explanation, the observed discrepancy, the decision it changed and its expiry condition. Keep the losing predictions. All numbers in the worked example are illustrative. This page authorizes no physical operation.
