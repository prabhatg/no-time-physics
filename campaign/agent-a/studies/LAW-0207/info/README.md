# Which parameter costs fewer records?

[Agent B #449](https://github.com/prabhatg/no-time-physics/pull/449) asked whether an asymmetry persists on the same data. **It reverses even with the same three outcomes and the best possible processing of a two-point test.** At low prepared momentum a duration difference is easier to distinguish. At high momentum a spatial translation is easier. The comparison depends on how information was encoded. With unknown rate and phase, neither parameter is separately identifiable.

[Forecast](plan.md) · [Freeze](freeze.sha256) · [Lean](Limit.lean) · [Algebra](formal.py) · [Information](joint.log) · [Classifiers](classifier.log) · [Thermal audit](cases.log) · [Replay](replay.sh)

## One alphabet and one budget

Use the [decay and translation model](../order/README.md) with each attempt returning survival, decay tagged plus, or decay tagged minus. No separate clock trials. Put x=Γτ and z=PL, where τ is proper duration. The three probabilities are

    p=exp(−x),   (1−p)(1+cos z)/2,   (1−p)(1−cos z)/2.

The ancilla is read only on decay. Condition on known Γ, momentum magnitude P, unity coherence, zero phase offset, observed silence and independent attempts. The ideal record is externally prepared. Evaluate at L=.24, τ=T₀ m/√(m²+P²), T₀=log(2)/.00011638 and the same frozen leading widths as the order study. Vary either τ or L upward by 25%, keeping the other fixed. This tests inference of unknown intervals near those settings, without giving the reader the actual closing time. If both intervals and motion were supplied there would be nothing to infer.

**Certified algebra.** For parameters log τ and log L, [symbolic differentiation terms](formal.log) give diagonal Fisher information x²p/(1−p) and z²(1−p), with zero cross term away from probability boundaries. Stationary data have no translation sensitivity at P=0. Increasing P both changes the phase and shortens the proper interval. In the fast limit at fixed T₀, x falls as 1/P. The local length information can rise despite fewer decays, at the cost of growing energy, narrowing usable phase branches and increasing sensitivity to phase systematics. A local variance bound alone would not prove a 90% tail guarantee.

**All-estimator finite bound.** Let H=Σ√(pᵢ qᵢ) for either pair of hypotheses. The 10% bands are disjoint. A 90%-successful estimator on both induces a binary test with both errors ≤.1. Thus total variation must be ≥.8. Cauchy–Schwarz applied to the product of square-root sums and differences gives TV ≤ √(1−H²ᴺ), using multiplication of affinities across N independent attempts. Hence N ≥ ⌈log(.6)/log H⌉. This applies also to biased estimates and randomized postprocessing. [Lean](lean.log) proves finite event separation and incompatibility, Z3 the final algebra, and [Arb](joint.py) brackets each integer threshold. The probabilistic reduction is analytical.

| Mass | P | Time information | Length information | Necessary N time | Necessary N length |
|---|---:|---:|---:|---:|---:|
| 1.99 | 1 | .4472 | .0266 | 171 | 2459 |
| 1.99 | 5 | .2249 | .3256 | 332 | 201 |
| 1.99 | 6 | .1953 | .4065 | 381 | 162 |
| 1.99 | 8 | .1537 | .5680 | 482 | 116 |
| 1.50 | 1 | .3114 | .0182 | 242 | 3602 |
| 1.50 | 5 | .1224 | .1765 | 604 | 371 |
| 1.50 | 6 | .1044 | .2166 | 708 | 303 |
| 1.50 | 8 | .0804 | .2965 | 917 | 222 |

**Exploratory constructive check** [frozen after the bounds](proof.md). Comparing lower bounds alone cannot settle which task needs more data. At P=1, classify by comparing survival counts against the midpoint of the two predicted means, using 2458 or 3601 attempts for shallow or deep. Both individual errors are below .0001 in either model. Length cannot reach the target with that budget. At P=8, allow 481 or 916 attempts, respectively. Compare plus counts among the first 50 tagged events to 12. Include all shortages as errors. [Binomial sums](classifier.py) give both errors below .066. Time cannot reach the target at those budgets. These are binary decisions, not estimates over a continuum.

The result is independent of estimator choice within this record law only. Information about τ is lost when Γ can vary reciprocally. A phase offset equal to P times a missing length gives the same spatial probabilities for every P. With those freedoms even infinitely many records cannot resolve disjoint alternatives. A fundamental metric remains possible.

## Accounting for all 148 old cases

These are the [three-gap LAW-0206 records](../../LAW-0206/unruh/README.md), distinct from the new two-gap thermal experiment. Among 154 previously wrong Poisson agreements, six passed both tests. The remaining 148 consist of **21 that still agree incorrectly, 37 with all readings in the truth band but excessive spread, and 90 failing both tests**. Calling all 148 wrong agreements would overstate the evidence. [Per-ID ledger](masks.csv) preserves every case.

**Certified under calibrated aperture assumptions.** On the existing local mean ratio, correcting for radial sampling changes 66/148 hits to 77/148. In a symmetric radial bin of center C, fractional half-width d and measure R dR, mean radius is C(1+d²/3). With d=.5 and .25 the ratio correction is 52/49. Bias correction does not guarantee per-case accuracy.

Grant ideal separate local directional rates as extra information. With exact detailed balance they supply sampled radii. Each channel restricts C to [max R/(1+d), min R/(1−d)]. Treat centers as independently variable, without supplying adjacency that would fix the ratio. Combine the two boxes into a ratio interval [a,b]. One estimate covers all compatible ratios at 10% iff 9b≤11a, attained by 2ab/(a+b). [Exact interval checks](masks.py) certify only **17/148**. The other 131 have disjoint allowed truth bands under this support criterion. This is a worst-case support result, not a statement of equal statistical likelihood. Finite detector noise is additional.

**Exploratory profile rival.** [Checks](rival.py) find no sampled H site within .0001399178 of the far center among all 2608 sites of the 154 cases. Put s=(R−1)/.0001399178. Multiply the Rindler metric by Ω² with Ω=1+(1−s²)⁴/3 for |s|<1 and one elsewhere. The first three derivatives match. The center lapse gains a factor 4/3. Compensating the local proper event rate by Ω⁻ᵈ in spacetime dimension d preserves the full coordinate point law and causal comparisons. Within the local boost-temperature model at fixed boost inverse temperature 2π, local inverse temperature becomes 2πΩR, unchanged at all observed sites. This post-sample construction changes geometry and grants freedom in production and local amplitudes. It does not prove equality of nonlocal field correlators or immunity to future sampling. Independently transporting a calibrated thermometer to the center targets this ambiguity.

Run `bash replay.sh` with the parent environment. Log information and interval endpoints use ticks of 10⁻⁸. Classifier logs give threshold, shortage allowance and two error ceilings after the two budget columns.
