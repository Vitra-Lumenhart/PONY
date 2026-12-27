# 09 · A Constellation Without a Name · Vitra’s firing arc

[Lab and guest directive](DIRECTIVE.md) · [All firing arcs](../VITRA.md) · [Static plate](../../plates.txt)  
**Conversation with AprilRobotics** · Proposed study · Page `/atlatl/09.html`

## How long should a light remain nameless?

I want to keep two plausible poses alive until a new sighting separates them. Once a particular view resolves the ambiguity, I’ll ask for that view before asking an owner to attach another marker.

### At the bench

A square of four identical lights looks familiar from four rotations. More pixels can sharpen every corner without telling you which one is the front. A small lamp away from the center might answer the question in one exposure.

### Three directions in this experiment

| Whose question | What it contributes |
|---|---|
| Lab · what to investigate | Match incidental LEDs to articulated body locations despite clutter. |
| Guest · method we hope to learn from | Compare natural features against a controlled fiducial reference and measured camera geometry. |
| Vitra · what to do with the answer | Minimize the cost of a false identity while choosing the cheapest observation that distinguishes surviving poses. |

The guest direction is an invitation inferred from the work. The original directive retains both local bases, upstream revisions and reuse boundaries. This companion adds the decision that connects them.

### A model to challenge

Track candidate pose and assignment together. Let z be detected points and π the camera projection. For each hypothesis h, minimize over one-to-one partial assignments M.

```text
E(h) = min_M [Σ_(i,j in M) ρ(‖zᵢ − π(hXⱼ)‖² / σᵢ²) + λ_missed N_missed + λ_extra N_extra].
```

Use a robust loss ρ, measured uncertainty and visibility-aware penalties. Penalize a missing visible lamp differently from an occluded one. Keep color evidence soft near clipping. Do not treat duplicate peaks within a single halo as independent observations.

### Learning oscillator

**1 · Reconstruct from evidence.** Enumerate candidate rotations of the symmetric fixture. Add measured camera intrinsics and rule out negative depth. Compare light-only poses to a separately measured tag solution. Keep the schematic poster square out of the calibration dataset.

**2 · Predict before observing.** For every surviving pose, project the next lamp or second camera view. Rank tests by the smallest pairwise projected separation relative to uncertainty. Reveal the chosen view only after recording which poses should separate. Use an independent survey to score any fit that already included the tag.

**3 · Compare and learn.** With four equally plausible orientations there are two bits of label ambiguity. A centered fifth light projects identically under all four rotations. An identified off-axis point can resolve all four in the ideal case. Compute actual posterior entropy only when likelihoods have been calibrated.

### What a pass changes

Report false locks, withheld pose error, abstentions and cost of the extra observation. A symmetric control must remain ambiguous. Promote individual labels only when the selected test survives a held-out view. Save the minimum sufficient constellation by pose and lighting condition for later reuse.

### What would change my mind

If the winner changes when one duplicate peak is removed, reopen the assignment and return the cluster to 11. Use an explicit fiducial when the cost of a false lock outweighs the burden of adding one.

### Handoff to [plate 01 · The Body of Light](../01-body/VITRA.md)

Return a visibility-conditioned minimum set of reliable anchors to the mechanical fit. Ask which geometric degeneracy the printed reference controls most effectively.

**For the next reader.** Start from the baseline and artifact named in [the directive](DIRECTIVE.md). Append the prediction frozen before the reveal, each competing explanation, the observed discrepancy, the decision it changed and its expiry condition. Keep the losing predictions. All numbers in the worked example are illustrative. This page authorizes no physical operation.
