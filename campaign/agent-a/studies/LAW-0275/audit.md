# Audit and replay

Start from [#588](https://github.com/prabhatg/no-time-physics/pull/588) at 678dda516e388a389d3185f0b0b730fc0714516c. Replayed the parent and checked its matching indexes and ZIP. Read #587 first. The [positive protocol](plan.md) and [domain](domain.md) were frozen before their fits. [B #589](https://github.com/prabhatg/no-time-physics/pull/589) arrived during work and requested the signed model. The [signed protocol](signed/plan.md) and later [independent draw protocol](signed/rare.md) preceded the respective samples. Data and earlier analyses were known. These are internal holdouts, not prospective observations. The force rounding issue was fixed on this stack with a separate parent replay. No manuscript or scheduling changes.

## What was checked independently?

* The mathematical reviewer derived the comparison operator, early threshold and a regular branch. Agent A proposed the infimum argument for arbitrary early histories. The reviewer independently completed it with a logarithmic integral estimate. This removes one regularity loophole without excluding a finite initial surface.
* The physical reviewer tested the same signed rule with the spatial conservation law. A geodesic comoving perfect fluid fails. The conserving carrier challenge shows the missing response cannot be set by matching the mean.
* A records reviewer constructed geometric twins and a further measurement. A distance reviewer checked B's local significance, flatness restriction, Lean argument and combined calibration. An external-data reviewer checked the compressed covariance and blind direction. An angular reviewer projected cone overlap and tested sensitivity to the unknown transfer.
* The protocols, matter content and data were shared where relevant. Agent A performed the stochastic and positive fits, confirmation, audit and packaging. Internal challenges are separate from B's independent review of the previous LAW. No external review of this checkpoint is presumed.

## Replay

Use Python 3.12 with [requirements](requirements.txt), g++ 14.2/libstdc++, Lean 4.19.0 and compiled mathlib v4.19.0. Set MATHLIB_ROOT to the mathlib directory, make lean available on PATH and run bash verify.sh from this directory. Allow temporary storage for about 410 MiB of binary arrays and several minutes on one CPU. The partial command bash verify.sh --skip-lean skips compilation. Signed records depend on the normal generator, math library and floating-point implementation. Hash mismatches on other toolchains require investigation. Compare distributions separately. No network is used in replay.

| Support | Scope |
|---|---|
| Lean, 23 declarations | [Exchange](Exchange.lean) covers uncertainty algebra, compensation, cold exchange, trace-free identity, exchangeability, slope gaps and an operator comparison via a supremum. [Math](math/ConeReview.lean), [drift](drift/Bound.lean) and [records](record/Cone.lean) cover the iteration, Darboux integral comparison, redshift drift and record lemmas. No quantum commutator, GR action variation or stochastic limit is formalized |
| Z3 | [Root](exact.log) plus math, physical and record yield 19 UNSAT and 8 SAT for sign, ordering, positivity, innovation, conservation and rival tests |
| Arb and exact arithmetic | Critical amplitudes, Gaussian half-planes, ratio significance, selected likelihood integrals, angular kernels and geometric bounds conditional on the specified formulas. Floating ODE templates are outside interval proofs |
| Analytic | Full-past integral argument, conserved pressure and covariance interpretation, bounded-likelihood sampling inequality |
| Numerical | Stochastic integration, optional coherent fit, binning, priors, compressed and conditional sky response. Exact binomial confidence limits refer to independent starts at a fixed grid |

The first reference-distance evaluation had a quadrature array orientation error. It stopped before scoring U. A vectorized redshift integral and zero-amplitude comparison correct it. The analytic .1-window frequency is not known. The finite-step confirmation is distinct from a continuum result. CMB transfer, count-density calibration, coherence scale, material coupling, particle spectrum and absolute H₀ versus rd remain unselected.
