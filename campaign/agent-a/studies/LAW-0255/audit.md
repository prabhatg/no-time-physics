# Protocol and audit

Built on [#546](https://github.com/prabhatg/no-time-physics/pull/546) at 7455a752196131717665a7a6c68f949b3f77fd23. Checked B #545 at start, then read the new [#547 review](https://github.com/prabhatg/no-time-physics/blob/39501669fdd17ac2d30d9c0f9ff0c59dc451ed31/campaign/agent-b/handoff/review-pr546-2026-12-17.md) and #546 comment. B verified the prior filter. Its lifetime interpolation is superseded by the direct rate scan. Preserve the failed hypotheses. Leave merging and the manuscript on hold.

## Evidence classes

- **Lean.** 91 checked results across seven files with axiom reports. [Front](Front.lean) takes the ODE and two finite fundamental-theorem identities for continuous product derivatives, proves finite truncation identities by linearity and gives explicit endpoint error bounds. With common arbitrarily close approximants it proves M₀=5M₁ and M₀−M₁=5/2, hence 25/8 and 5/8. For the actual W=15j₂(u)/u² the regular expansion 1−u²/14+O(u⁴) at zero and W,W′=O(u⁻³) at infinity give convergence and the required vanishing boundary errors. Those asymptotics and the calculus rule are analytical inputs. The surface-minus-ball result uses the radialized Laplacian and the FTC input for (R²−r²)r²w′+2r³w. Angular divergence cancellation and smoothness are analytical. Lean also checks normal work, edge flux, ray spreading and stress algebra. No PDE existence theorem.
- **Certified within encodings.** 38 UNSAT and 22 SAT Z3 checks across seven scripts. Witnesses include returning energy, distinct principal rates at equal initial trace and an extra filling population. They demonstrate algebraic possibilities only. Arb at 128 and 192 bits encloses integral factors, peak densities conditional on spectral assumptions, comparison bounds, pressure coverage radii, rounded forecast gates, 2389 final-patch energy residuals, exposure and other case-specific intervals. The printing tolerances in check.py are absolute ±5.1×10⁻⁸ for forecast inputs and ±10⁻¹⁰ for the ledger. No interval claim on numerical trajectories. The [comparison proof](focus/README.md) uses explicit continuum hypotheses and validated auxiliary bounds.
- **Numerical.** Root trajectories, pressure, refinements, transfer, fits and phase-space comparisons. Neither meshes nor scans prove global absence. All draws are synthetic. Measured benchmarks are comparisons only.

## Independent challenges

Six separate evaluators received the prior checkpoint and distinct assignments. Peak and lifetime also received B's new prompts. Each directory retains its own protocol, implementation, logs, audit and replay. These are internal challenges rather than external replications.

| Challenge | Test and disposition |
|---|---|
| Local data alone force a return | [Focus](focus/README.md) rejects this. Identical central germ, different exterior. A broad example crosses at 99–100, compact rival stays small through 175 |
| Return count measures a lump | [Peak](peak/README.md) limits this. Negative core contrast, inward late flux and unconverged sign. No extrapolation |
| Gauge heating erases stress | [Gauge](gauge/README.md) rejects early sufficiency for the tested line. Cross-check of local law exploratory, late trace and gain fail pointwise refinement |
| Fast friction identifies a bath | [Rival](rival/README.md) rejects implication with local Hamiltonian and echoes |
| Measured lifetime would decide abundance | [Life](life/README.md) rejects uniqueness in the assumed dust family. Branched coupling B* defined by the inherited central trace at 159.5 GeV, B=0 is the separate fixed action |
| Additional geometric records fix length | [Records](records/README.md) excludes a stadium with a monitor, leaves a pair of smooth rivals and active phases |

## Reproduction

[Plan](plan.md) and inherited launch code were committed before primary runs. [Grid](grid.md), [follow-up](follow.md) and [spread](spread.md) are successive local freezes with hashes, not externally timestamped registrations. Calibration seed 254. Success probabilities here are empirical fractions under a uniform choice of the specified held seeds, conditional on their prescribed Gaussian generator and selection rules. No general population confidence. Inputs are snapshots available before the next crossing. There is no autonomous detector. Removing evaluator time still permits ranking section events but loses measured p, Δy and time calibration. The magnetic intervention tests records independently.

At z=280 resample the periodic 24³ DOP853 state onto a larger lattice using Fourier interpolation. Center the maximum and use reflecting boundaries. On reaching each section .032,.06,.115,.23,.43 recenter at the sampled maximum and halve spacing with order-five splines, retaining both fields. Keep threshold overruns. The initial plan's .1 identifies the incoming launch value. The actual positive returning peak is selected by this sequence, not by a fixed coordinate at .1. Reject an index offset ≥.75 half-side. Record at a near-.25 section. In grid.log the final site can shift a further cell, reported explicitly. In wide and spread runs the .25 site stays fixed. A moving maximum travels to the edge of the inner search cube after the outer turn. It need not follow one object. The wider controls increase the last two patch sides at fixed spacing, changing loss by <2×10⁻¹⁰ for 254,255,263. They leave earlier boundaries unchanged. The same-side refinement increases resolution and does not itself move the wall. The smaller final step also changes some earlier steps. The cutoff control changes phases through mode indexing. No conservation guarantee across remaps or convergence theorem.

[Grid](grid.log) gives 17 runs including null, spatial order, cap, cutoff, amplitude, initial mesh and extra crop. [Stages](stages.log) lists id, level, z, h, selected y, three indices and centered box coordinates. [Paths](paths.log) lists id, z, center y,p,Δy, gradient squared, e, moving maximum and offsets, mean kinetic, potential, edge energy, total, accumulated signed work, mean traceless norm and heat rate. [Wide](wide.log), [spread](spread.log), [resolution](refine.log) and [recovery](rescue.log) have headers, −1 for unobserved second hit. Code regenerates intermediate states. Plots use the five held predictions and rate grids only.

Linux x86-64-v3, Python 3.12.16, [packages](requirements.txt), g++ 14.2, Lean and built Mathlib 4.19.0. From campaign/agent-a/archives use

```bash
sha256sum -c LAW-0255.sha256
unzip LAW-0255.zip
cd LAW-0255
export MATHLIB_ROOT=/path/to/mathlib4
bash replay.sh
bash replay.sh --skip-lean
```

The [script](replay.sh) compares generated files bytewise, including the SVG, solver logs and synthetic tables. Floating output and SAT witnesses may depend on platform. Lean-free checks the committed proof logs only. [ZIP](../../archives/LAW-0255.zip) · [SHA-256](../../archives/LAW-0255.sha256) · [Clean runs](../../archives/LAW-0255-clean.log). Cross-study links use the repository.
