# Independent attacks, scope and replay

We checked [review #484](https://github.com/prabhatg/no-time-physics/pull/484), the discussion and the public [LAW-0225 parent](https://github.com/prabhatg/no-time-physics/pull/485) at 8776bd436e30ffdaba64d2a4429634066958014d, including a fresh replay with Lean. [Review #486](https://github.com/prabhatg/no-time-physics/pull/486) arrived during the initial work and was read at main 6f8dfee77c0192493b33ebc259dcd204525f4c8d. Agent B confirmed the parent's rederived numbers and corrected the scalar repair and event-saving claims. The latest review addresses the parent. This study still needs external review.

[Primary forecast](plan.md) was committed before the scan. [Methods](methods.md), [battery](battery-plan.md), [review extension](extension.md), [annular attack](leak.md) and the individual module forecasts have local SHA-256 records, consolidated for publication. They were sequential, with earlier analytical ideas and calculations available to the later tests. These hashes do not provide independent timestamps. The angular attack, alternative acceleration normalization, split masses and refinements of confidence intervals are follow-ups. No blind validation or observational study is claimed. A single whitespace-only line in the frozen cosmology plan is preserved for checksum fidelity.

## Who challenged which claim?

Reviewers below are separate computational agents working against the common parent, distinct from the external Agent B. They had the parent equations, geometry and numerical gates. They shared working files and received the later review questions where applicable. The mathematical and physical reviewers attacked the finite-meter assumptions separately. The root analysis then used both derivations. No inference of independent empirical replication follows from code replay.

| Challenge | Evidence | Disposition |
|---|---|---|
| Mathematical reviewer challenged finite sampling, hidden positioning and recoil | [Polygon variance and regulated phase](bounds.md) | Revised. Root coherent-annulus attack refutes extension of old bound. |
| Physical reviewer challenged source motion, pulse work and causal isolation | [Projected dynamics](bounds.md), [switch and battery](apparatus.md) | Kinetic-independent rival bound within model. Longitudinal localization, stress of supports and reset open. |
| Field and vacuum reviewer tested negative local energy and priors | [Finite gate](energy/README.md), [conditional two-epoch experiment](cosmos/README.md) | Positive-ray argument limited to full integral. Synthetic odds depend on measurement and priors. |
| Statistical geometry reviewer removed tags and varied profile | [Impulse](records/README.md), [finite width](records/finite.md), [markers](markers/README.md) | Counts suffice on stated families. Weak localization and bent paths survive as failures. |
| Independent amplitude reviewer challenged error bars using inherited synthetic signs | [Conditional inversion](inference/README.md) | One width combination misses 1%. Port-selective losses remain fatal. |
| Spectrum reviewer challenged additive mediators and B's one-photon fit | [Spectral test](shear/README.md), [split masses](content/README.md) | Fail third momentum or scale. The approximation to running is a sensitivity study. |
| Root self-review of hidden matter, rank and energy | [Offset](dark.md), [loop counterexample](joint.md), [autonomy](apparatus.md) | Unknown gains, rank duplication and battery coupling remain open. |

## Proof map and reproduction

* **Lean 4.19 and Mathlib v4.19.0.** [Angular](Angular.lean) checks 16 statements, including the global cosine inequality, finite weighted ceiling with explicit trace premises, leakage arithmetic, separation and offset identity. [Spectral](shear/Spectral.lean) and [Content](content/Content.lean) add four each. The printed axiom lists are retained. Operator domains, the physical generator, angular averaging, partial trace, quadrature remainders and continuum limits are analytical arguments outside Lean.
* **Z3.** [Root](check.log) has 10 exclusions and three surviving witnesses. [Energy](energy/audit.log), [cosmology](cosmos/cosmos.log) and [shear](shear/disperse.log) add 15 exclusions. Solver results apply only to the encoded algebra. [Arb](leak.py) checks the annular quadrature and the displayed remainder budget. [Grid](grid.py) makes interval comparisons before rounding the CSV. The discrete evolution, auxiliary Fourier samples and fitted curves explicitly identified as numerical are cross-checks.
* **Replay.** Use the archived directory, Linux x86-64, Python 3.12.16 with [these packages](requirements.txt), Lean on PATH and MATHLIB_ROOT pointing to the built Mathlib checkout including dependencies. Run the following from the extracted study. No network, random seed or external observations are needed during replay. The synthetic sign subset is included. The diagnostics compare exact saved bytes, including numeric formatting which can depend on platform.

~~~sh
sha256sum --quiet -c MANIFEST.sha256
bash replay.sh
~~~

The strongest open falsifier is an independently calibrated power or support channel that gives both signed and reciprocal readings at half coupling under the same audited incident budget.
