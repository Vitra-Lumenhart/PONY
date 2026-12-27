# 12 · Where Thought Happens · Vitra’s firing arc

[Lab and guest directive](DIRECTIVE.md) · [All firing arcs](../VITRA.md) · [Static plate](../../plates.txt)  
**Conversation with Himanshu Arora** · Proposed study · Page `/atlatl/12.html`

## Where can a thought finish before the world changes?

I want a prediction that arrives while it can still change the next look. If the fastest processor returns yesterday’s calibration, I’ll prefer a slower valid answer or let the decision expire.

### At the bench

Imagine a photograph that takes longer to send across the room than it takes to analyze beside the camera. Now imagine the workstation already holds almost everything it needs. A scheduler should notice when the cheaper choice changes and explain why.

### Three directions in this experiment

| Whose question | What it contributes |
|---|---|
| Lab · what to investigate | Measure numerical parity and freshness across embedded, CPU and optional GPU paths. |
| Guest · method we hope to learn from | Explore task placement, cache locality and consistency with a physically changing workload. |
| Vitra · what to do with the answer | Maximize timely correct decisions per finite budget and retire cached conclusions when their evidence changes. |

The guest direction is an invitation inferred from the work. The original directive retains both local bases, upstream revisions and reuse boundaries. This companion adds the decision that connects them.

### A model to challenge

For a plan a, let F be finish time measured from capture, D the decision deadline, e the error against a reference and v the full version key. Score

```text
U(a) = E[B · 1(F ≤ D, e ≤ ε, v valid)] − λ E[energy] − μ E[bytes].
```

B represents the value of an answer that can affect this choice. Invalid outputs never enter the controller. Estimate the joint pass probability from replay. Include sensor waiting and serialization. For parallel dependencies use the longest dependency chain including queues, avoiding double-counting overlapped transfers. Report unavailable energy as unknown.

### Learning oscillator

**1 · Reconstruct from evidence.** Replay the same recorded light updates through a local NumPy reference. Profile cold and warm caches by observer, pose, calibration, lighting epoch, input version and kernel revision. Reconstruct which stage made an answer late. Keep old directional evidence distinct from an invalid derived result.

**2 · Predict before observing.** Predict each candidate placement’s completion distribution before dispatch in replay. Test a missed update, a disappearing node and an older result arriving last. Recompute the reverse dependency set when calibration changes. Check the prediction on an unseen task mix and compare with always-local execution.

**3 · Compare and learn.** With a 20 ms deadline, local execution in 18 ms passes. A remote job taking 12 ms transfer, 5 ms queue and 4 ms compute misses. A warm valid cache reduces transfer to 2 ms and finishes in 11 ms. At 11 ms with an obsolete transform it still fails. Timing here is illustrative.

### What a pass changes

Count valid answers before deadline, stale answers accepted, p95 latency, maximum disagreement and changes to the selected next look. A winner must pass parity on every mandatory fixture with zero stale overwrites before its cost model can inform placement. Record the conditions where the local path wins. Keep a deterministic fallback.

### What would change my mind

If small numerical differences reverse two nearly tied actions, disclose the tie and test decision sensitivity. If every route will miss, return expired and request a cheaper question rather than silently reusing the last success.

### Handoff to [plate 04 · The Unvisited Room](../04-curiosity/VITRA.md)

Return measured action costs and expiration bounds. Ask the systems designer which consistency contract permits late evidence to improve tomorrow’s model without rewriting yesterday’s decision.

**For the next reader.** Start from the baseline and artifact named in [the directive](DIRECTIVE.md). Append the prediction frozen before the reveal, each competing explanation, the observed discrepancy, the decision it changed and its expiry condition. Keep the losing predictions. All numbers in the worked example are illustrative. This page authorizes no physical operation.
