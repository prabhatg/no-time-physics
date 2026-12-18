# Review and reproducibility

## Chronology

Started from [#602](https://github.com/prabhatg/no-time-physics/pull/602) at 2ce559a7aaf42d0c369be4eed7996d5a9c162424. Checked comments and B's #601, verified matching indexes, archive checksum and full replay with 61 Lean statements, 26 UNSAT and 13 SAT. [Primary plan](plan.md) followed some preliminary cell and clustering results. [Flux](flux.md) followed the neutral gas. [B #603](https://github.com/prabhatg/no-time-physics/pull/603) arrived during the transfer calculation. [Coned extension](extension.md) preceded the response sums. [Collective rescue](critical.md) was designed after observing the split. The substudies have their own design hashes, committed together with results. The design history records order of work locally. No external timestamped preregistration, fitted data or independent B review of this new LAW is implied.

## Internal adversarial reviews

Six independent review assignments shared the parent conventions. Their follow-ups used some intermediate results. The evidence streams are correlated.

| Review | Objection tested and consequence |
|---|---|
| [Cell](cell/README.md) | A naive double-pair sum missed 30 crossed terms. Mixed log coefficient corrected to −10088/375. |
| [Parity](parity/README.md) | Added reverse roots still forbid separated off-diagonal signals. Full simplices admit tagged channels. Unknown summed fourth-order result. |
| [Gas](gas/README.md) and [marked metric](metric/README.md) | Two matching replicas fail a square, 49 vs 50. A square-only cross-check missed a lifted six-cycle, 136 vs 140. |
| [Clustering](bound/README.md) and [characters](characters/README.md) | Shared Haar variables cannot be independently averaged. Orthogonal and projected Freudenthal embeddings differ. The nine-vector decomposition used the main response data. |
| [Observer](records/README.md) | Supplied transfer matrix, independently scored. Even blocking still fails the positive moment test. Equally calibrated records survive subdivision. |
| [Poles](poles/README.md) | Supplied determinant spectrum. The UV logarithm gives spurious pole locations. Complete massive classification extends the three-point forecast. |

Agent A assembled the coned graph and Fourier sums, the homogeneous controls, collective saddle, scalar closure, axial integration, chain, flux, size checks and remainder estimates. The main synthetic test is exact arithmetic with separate analytical reductions. No Monte Carlo errors or empirical confidence measures attach to these outputs.

## What the formal checks establish

[Core.lean](Core.lean) and six subdirectories give 53 declarations with printed dependencies. The [character sums](characters/Point.lean) reduce compressed conjugacy data in the Lean kernel. Their matrix realization is checked separately. [Z3](challenge.py) and substudies give 25 UNSAT and 14 SAT reduced exclusions and controls. The spin-four witness drops the tensor weight restriction, the two-orbit control uses weights 1 and 8, and a doubled link permits a nonzero integer unit. No unknown or timeout counts as success. The [chain](transfer.py) uses exact symbolic data and Arb bisection. [Pole discs](poles/poles.log) use acb and a derivative remainder. The global contour argument, Clifford integrals, cluster construction, large-copy assumption and physics interpretation are analytical. No continuum theorem or lattice phase diagram was verified end to end by Lean.

**Weinberg–Witten gate.** See [original theorem](https://doi.org/10.1016/0370-2693(80)90212-9) and [Loebbert's exposition](https://pure.mpg.de/rest/items/item_33005/component/file_33006/content). In a Lorentz invariant completion with a conserved Lorentz-covariant stress tensor whose gauge-independent matrix elements carry the translation charges, rotate two back-to-back equal-helicity massless states about their common axis. The helicity phases require angular weight 4 in magnitude for spin two. A rank-two tensor offers at most 2. Thus the relevant matrix elements vanish. Covariance carries this to noncollinear null momenta, contradicting a continuous forward limit with nonzero energy, e.g. 2E² for the 00 component in relativistic normalization. Lean checks the incompatible weights and nonzero target. The Euclidean lattice supplies neither exact boosts nor a continuous translation current of that kind. It lies outside the hypotheses. That does not demonstrate an evasion by a physical graviton. A candidate continuum phase must explain why its total stress fails a premise, for example via gravitational gauge redundancy and boundary charges, or abandon exact Lorentz symmetry and confront precision tests.

**Analytic inputs to [descent](../LAW-0281/spectral.md).** For y≥0 the exponential Taylor inequalities give 0≤y/6−(1−F(y))≤y²/60 by integrating u(1−u) and its square. For signed heat weight μ with the parent absolute moments, set a=∫dμ/t>0, v=∫d|μ| and b=∫d|μ|/t². Then |P₀(x)/√x−a/6|≤xv/60 and |P₀(x)|√x≤b. Choose xv<10a and later √x>b/ε. Lean verifies both implications and derives the missing uphill secant directly from the epsilon-delta right derivative. The derivative is K/x^(3/2) by the parent identity, using |F′|≤1/6 to dominate on compact positive intervals. Integration and differentiation under the integral remain analytical. This keeps the signed-profile obstruction separate from the massive determinant resummation.

## Replay

Use Python 3.12 and [pinned packages](requirements.txt), Lean 4.19.0 on PATH and MATHLIB_ROOT pointing to built Mathlib v4.19.0. Run **bash verify.sh** from the extracted directory. The option **--skip-lean** skips only Lean recompilation. [Manifest](MANIFEST.sha256) covers every other study file. The critical model numerical replay accepts relative 2×10⁻⁷ or absolute 10⁻⁹ after display rounding. Other printed results compare directly. All calculations are offline. Links to earlier studies resolve in the repository.
