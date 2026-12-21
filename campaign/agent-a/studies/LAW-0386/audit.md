# Research and adversarial checks

Read [Agent B #816](https://github.com/prabhatg/no-time-physics/pull/816) and the [discussion under #815](https://github.com/prabhatg/no-time-physics/pull/815) before freezing [the design](https://github.com/prabhatg/no-time-physics/commit/f47906209d24980cfe087a319dd5393604bf9177). B reproduced the parent Python replay and several scalar checks. B has not reviewed this new certificate. An additional comment under #815 specifically warned about common torque data and counting the stable prior volume twice. Both warnings were incorporated.

## Project precedents

[All 385 earlier IDs](history.tsv) were screened against the versioned 0385 index, historical study summaries and the [810-claim inventory](https://github.com/prabhatg/no-time-physics/pull/810). Rebuild separately with [screen.py](screen.py) and claims.tsv from 17703141bdc3c4db456a69aebcb3342cfbc28bd4. IDs 0014 and 0030 are non-folder records. This is a relevance screen with targeted reading, not a new formal audit of every study.

* [0278](../LAW-0278/README.md) excludes a positive massive propagator for the stated integrable event-only rules. [0302](../LAW-0302/spectrum.md) distinguishes bare and signed two-count responses and the inverse-pole threshold. [0303](../LAW-0303/inversion.md) supplies the crucial no-go and the exact cone and interior representation. The finite sign failure in 0385 was anticipated by 0303. The finite-polynomial-in-square-root extension and the new positive correction address that omission.
* [0340](../LAW-0340/README.md), 0362, 0370, [0382](../LAW-0382/state.md) and [0383](../LAW-0383/state.py) separate stabilization, state positivity and restriction. The old weighted state is reused. We test a new detector on the six-layer equation. A finite covariance never established the continuum measure.
* 0058, 0217, [0223](../LAW-0223/inverse.md), 0319, 0333, 0373, 0384 and 0385 are relevant to held-out clocks, the difference between conformal and proper time, density rivals, spatial inversion and singular probes. The [0385 handoff](../../LAW-0385-handoff.md) already proposed the ordered-pair statistic and all-past comparison.
* The 0262–0273 reports track the force, unification, broken symmetry, reheating and cold matter. [0273](../LAW-0273/force.md) and [0385](../LAW-0385/experiment.md) already address the two exclusion conventions. Here the original point serves as a control. The continuum prediction is different.

## Literature checked before release

[Aslanbeigi, Saravani and Sorkin](https://arxiv.org/abs/1403.1622) give generalized causal set d'Alembertians and evidence of 4D instability. [Belenchia, Benincasa and Liberati](https://arxiv.org/abs/1411.6513) analyze nonlocal scalar fields and their massive continuum. [Saravani and Aslanbeigi](https://doi.org/10.1103/PhysRevD.92.103504) propose nonlocal dark matter. [Low-energy signatures](https://doi.org/10.1103/PhysRevD.94.061902) already use detector response to constrain nonlocality. The complete Bernstein and Stieltjes reciprocity theorem and positive spectral construction are established mathematics. [Jones and Yazdi](https://arxiv.org/abs/2606.00311) discuss spectral asymptotics of the commutator, a different spectrum from invariant mass. A [2026 preprint on GWTC-3 ringdown](https://arxiv.org/abs/2603.16026) studies retarded positive kernels in a gravitational setting. Its model-specific bounds cannot be imported into a scalar static ansatz.

[Surya's review](https://doi.org/10.1007/s41114-019-0023-1) gives the ordering-fraction context. [Causal overlaps](https://arxiv.org/abs/2401.17376) already provide spatial information. The singular-power-host comparison builds on these ideas. For the force calculation see the primary [Lee paper](https://arxiv.org/abs/2002.11761), [UW numerical tables](https://digital.lib.washington.edu/researchworks/bitstreams/6013936a-da00-42b7-ba0a-4dff0cb05bf8/download) and [short-range review](https://arxiv.org/abs/2605.18212). The 2026 search included nonlocal spectral positivity, causal-set stability, detector switching, cosmological ordering fractions, positive gravity kernels, static tests and non-Yukawa likelihoods. No identical clipping calculation with these coefficients and complete tail bounds was located. There is no claim of priority or discovery.

[Follow-up review, rival, pulse recalculation, detector power and interval correction](challenges.md)

## Review ledger

Three model reviewers had the same project question, shared parent code and model assumptions. The spectral reviewer challenged the truncated repair, supplied the Fourier argument and the moment and gap checks. The degree reviewer tested the prior integration, discovered reentry and wrote the numerical and witness routines. The experimental reviewer challenged the likelihood, identified the signed-table Gram ambiguity and supplied the conditional harmonic inequalities and apparatus calculation. The author combined and checked their work, implemented the finite detector, reconstruction, static enclosures and fit controls, and checked the primary table values. The roles were collaborative, without a blinded replication.

|Challenge|Disposition|
|---|---|
|A local square root might suffice|Resolved for finite polynomials with the exponential window by the [imaginary-axis test](spectrum.md).|
|Spectral gaps might conceal unstable or massive poles|Resolved at the minimally corrected anchor by the [gap bounds](gaps.log).|
|A positive state might imply a particle spectrum|Refuted by the [finite detector](tests.md) and 0303 together.|
|First exits might miss stable pockets|Confirmed. All detected radial intervals contribute. Unresolved angular and narrow-window integration errors remain.|
|A preassigned power might leak simulator time|Exponent held out. The power family and constant recording efficiency remain assumptions. [Empty spatial cones](clocks.md) remain unresolved.|
|Separate fits might fix a continuum potential|Refuted even in a common local Gaussian approximation. [Conditional ceilings](force.md) are severely limited by geometry and gravitational calibration.|
|A formal positive continuum might already define a finite theory|Open. Mean approximation of the operator, not convergence of random inverses, is justified.|
|Matter and detector backreaction|Open. Sources, switching work and prepared host are external. The standard and all absolute calibrations can drift together.|
