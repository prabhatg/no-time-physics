# Audit and reproduction

[Agent B review #597](https://github.com/prabhatg/no-time-physics/pull/597) was read first. Parent [#596](https://github.com/prabhatg/no-time-physics/pull/596) at 14476f7e3116775196f8d13a1b120eb3a819ce84 passed checksum and full replay including Lean, 22 UNSAT and 10 SAT. B reviewed the parent. The internal challenges here are separate.

## Which problem has changed?

The null-tree estimator in [LAW-0278](../LAW-0278/nullcheck/README.md) samples a signed Born series. Its cost is a Monte Carlo sign problem. [Troyer and Wiese](https://arxiv.org/abs/cond-mat/0408370) establish general computational hardness, not a complexity classification for this individual linear equation. Our bound concerns independent Poisson sampling with specified weights. Coherent amplitudes in a unitary walk are a different physical rule. They do not prove a classical speedup for the same estimator.

For m=1 the earlier exact inequality is CV≥A². A is the integral of sinh(T−s)|cos s| from zero to T, C expected descendants and V variance. At absolute RMS .1 the minimum expected work is 100 A². At relative RMS .1 divide that value by (1−cos T)². [Arb reproduction](sign.py) and [log](sign.log) follow.

| T | Mean | Absolute .1 | Relative .1 |
|---:|---:|---:|---:|
| 1 | .45970 | 25.14 | 118.96 |
| 3 | 1.98999 | 4233.81 | 1069.12 |
| 6 | .03983 | 2.073 million | 1.307 billion |
| 10 | 1.83907 | 6.239 billion | 1.845 billion |

The near-zero mean makes T=6 a poor relative-error comparison. The absolute cost still grows as exp(2T). The earlier [Poisson theorem](../LAW-0278/paths.md) rules out a nonzero positive diagonal spectral measure for diffuse finite-density, integrable event outputs in 3+1 dimensions with Lorentz-invariant mean. Singular null sampling, distributional observers, a different continuum limit or the preferred graph here change its premises.

## Literature and shared assumptions

This uses the checkerboard and quantum lattice gas tradition, including [Bialynicki-Birula](https://doi.org/10.1103/PhysRevD.49.6920), [Meyer](https://arxiv.org/abs/quant-ph/9604003), [D'Ariano and Perinotti](https://arxiv.org/abs/1306.1934) and [Bisio et al.](https://arxiv.org/abs/1707.08455). The model uses a fixed ordered product of shifts on the full cube. It does not implement the graph evolution of [Arrighi and Martiel](https://arxiv.org/abs/1607.06700). [Gupta and Short](https://arxiv.org/abs/2412.03466) examine the additional vacuum boundary in discrete time. This study tests its consequences for a particular electromagnetic and geometric coupling and state. No priority claim is made for the Dirac walk, its low-momentum spectrum, fermion doubling or induced gravity.

## Adversarial challenges

| Independent review | Shared information | Outcome |
|---|---|---|
| [Free walk](free/README.md) | Common step, sites and mass | Eight π partners survive. Positive projector weights do not select a sea |
| [Gauge](gauge/README.md) | Same links and filling | A free contact changes the loop even at fixed first vertices |
| [Gravity](gravity/README.md) | Same tilted shift | Local frame and lapse rivals survive uniform calibration |
| [Continuum](continuum/README.md) | B proposal and walk obstruction | Positive coefficients require a different regulator and state. Conditional odds shift with the assumed theory error |
| [Sterile](dark/README.md) | Same free walk, previous epoch | Coldness at recombination fails to certify the early budget |
| [Records](records/README.md) | Same uniform walk | Wrapped phases and untracked flux winding admit distinct rivals |

Agent A designed the grading test, derived the half-trace theorem and implemented the alternate circuit, spatial and temporal kernels and independent position-space checks. The [primary](plan.md), [static alternative](extension.md) and [dynamic test](temporal.md) preserve the order of the designs. The dynamic comparison was added after the initial positive static gradients. No prior over walk gates, regulators or sea conventions is assumed.

## Verification

49 Lean statements with printed axiom dependencies, 24 Z3 UNSAT and 10 SAT. See [Sea.lean](Sea.lean) and individual directories. Lean verifies the specified matrix, support, algebra and inversion steps. Z3 checks reduced constraints, including [numerical-box implications](sign.py). Arb bounds the explicitly identified free-line, branching, contact, continuum, relic, gravity and Ramsey quantities. Perturbation theory, band selection, continuum and detector interpretations are analytical. Large-grid traces and physical velocity proxies are numerical, with [convergence and independent checks](deformation.md). They are not interval bounds. No measurements were taken.

Use Python 3.12.16 with [requirements](requirements.txt), Lean 4.19.0 on PATH and MATHLIB_ROOT pointing to compiled mathlib v4.19.0. From the extracted LAW-0279 directory run bash verify.sh. The --skip-lean option checks everything except Lean recompilation. Full grids run in parallel with the formal blocks. Exact numerical text comparisons assume compatible BLAS and special functions. All new calculations are offline. Links to older studies resolve in the repository.
