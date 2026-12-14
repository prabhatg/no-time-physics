# Adversarial review and reproduction

## Independent attacks

Two AI reviewers received the design before scoring. One challenged the information and first-passage claims. The other audited the physical source, conservation, direction and timing assumptions. Both then reviewed implementation files. They supplied analytical arguments and numerical spot checks, so their work forms part of model development. This is not blind external replication.

| Objection | Resolution or remaining limitation |
|---|---|
| An outgoing density matrix for each definite path may not fix a superposition | **Scope-limiting.** A common phase change on the orthogonal mode preserves 1,782 branch-output comparisons while changing the hold coherence. A joint phase probe is sufficient. |
| Momentum calibration can miss a phase difference between paths | **Reproduced.** Opposite phases preserve the full direction tables. The hold probe recovers real and imaginary components. Necessity of two quadratures for a single real-valued forecast has not been established. |
| A continuation that changes the target sign can preserve the entire preceding record | **Open.** Stable comparison gates and sign calibration are essential. Swapping the directions reverses tagged recoil without changing any prediction score. |
| Returning to the first level cannot delete an exported copy by a purely local inverse | **Resolved in wording and scoring.** A revoked record loses validity. It need not be physically blank. An ungated program eventually returns at positive temperature. End-of-supply is not a clock visible to A. |
| The lead can be coherent at equal energy | **Reproduced.** A real off-diagonal changes reverse probability. An imaginary one leaves mean energy and completion fixed but changes accuracy. Initial entropy and free energy differ. [Control](coherent.csv) |
| Momentum and gravity can be misassigned | **Scope-limiting.** The conditional stress table subtracts incoming legs, includes the program mass and counts both recoil partners. Free scattering, focusing, signed ports, extraction, absorption and a linear gravity law are additional assumptions. No signed b kick is inferred solely from A. |
| A static bond is not a complete autonomous laboratory | **Open.** The single-link calculation eliminates a prescribed collision duration. A finite ordered supply, preparation, nonoverlap and program monitoring remain external physical resources. |

## Frozen sequence

1. [Primary model and protocol](https://github.com/prabhatg/no-time-physics/commit/8ed3e8768e1bf253a1dabaec6f6930d0f5d3f0e9) preceded scoring. An illustrative L=3 calculation supplied by a reviewer was excluded.
2. [Coupling and survival control](https://github.com/prabhatg/no-time-physics/commit/81278626557bad8f022b33f9b6c9e2a7873f4390) preceded the numerical sweep. The distinction between finite and unlimited supply is essential.
3. [Mechanical calibration](https://github.com/prabhatg/no-time-physics/commit/1ff8ccfca708998c6a02994fec8d1baba798cd3f) was derived after the first phase tests and frozen before its own evaluation. The overlap-one conjugate pair, coherent lead continuation, entropy identity and full-register audit are exploratory extensions.

## Reproduction

[ZIP](../../archives/LAW-0121-replay.zip) · [Checksum](../../archives/LAW-0121-replay.sha256) · [Clean replay](../../archives/LAW-0121-clean.log) · [Versions](environment.txt) · [Manifest](MANIFEST.sha256)

Check the ZIP with sha256sum -c LAW-0121-replay.sha256. Unzip, enter LAW-0121 and run **bash verify.sh**. It checks every archived file, copies just the inputs to a temporary directory, reruns the numerical and formal work and checks the regenerated manifest. Exact hashes assume the listed builds and fonts. No network, private inputs, random sampling or empirical uncertainties. Repository-relative links point to the checkout.

| Source | Evidence and limits |
|---|---|
| [collision.py](collision.py), [experiment.py](experiment.py) | Exponentiated collision blocks, traced thermal cells and a 2×2 branch matrix, with comparison amplitudes evaluated at the endpoints. 648 primary rows plus 648 rivals and 5,184 accumulated history rows. [Log](experiment.log) |
| [passage.py](passage.py) | Independent polynomial first-passage computation plus scalar charge accounting. Maximum absolute residual across the recorded primary comparisons below 7.2×10⁻¹⁴. |
| [controls.py](controls.py) | Four stationary wave numbers, phase scan, reverse rates, survival, purification and coherent input. [Log](controls.log) |
| [momentum.py](momentum.py) | Direction flips, interval stresses, vertex boosts and two-quadrature calibration. [Log](momentum.log) |
| [audit.py](audit.py) | Independent propagation of the full 256-state two-station density blocks, with explicit sign dephasing, for five cases. Shares the elementary scattering matrix. Includes a separate one-step thermodynamic identity. [Log](audit.log) |
| [figure.py](figure.py) | Uses [sweep](sweep.csv) and [audit](audit.csv) rows. |

The floor of 10⁻¹⁰ applies to deterministic residuals. It is well below the directional and interference effects reported. There is no claim that these effects are resolvable in a laboratory. Common uncertainty in the thermal ratio, gap, flux calibration and phase alignment moves many predictions together. The sensitivity estimate in the [derivation](theory.md) isolates error in the flip probability at fixed other parameters.

## Formal checks

[Paths.lean](Paths.lean) proves nine declarations including net transfer over arbitrary finite words, displacement and reverse count, a product bound for scaled nonnegative path moduli, pooling over selected histories and removal of silent events. [Paths axiom output](paths.log). [Transfer.lean](Transfer.lean) proves twelve declarations on the hitting potential, finite horizon, cleared phase inversion, impulse algebra, rival ambiguity and persistence of distinguished records. [Transfer axiom output](transfer.log). The integer-scaled proof assumes matched denominators. The real and complex path argument uses the triangle inequality and is given analytically. The kernel did not verify the Hilbert-space model, thermodynamics, gravity or empirical validity.

[adversary.py](adversary.py) emits [32 explicit queries](queries.smt2) over linear integers and nonlinear reals. [Results](solver.log) include 25 unsatisfiable failures, seven satisfiable consistency witnesses and no unknowns. Each Python solver call has a 10 s timeout. The [standalone solver](standalone.log) must match. Witnesses exercise a path with a reversal, an independent transverse tidal component, opposing common phases, opposing branch phases, orientation swap, an imaginary lead coherence and the zero-overlap degeneracy. Several values are fixed on purpose. The script verifies the models and maps them to paths or physical examples. These are scoped algebraic checks.

## Background

The physical framework draws on [repeated-interaction models](https://arxiv.org/abs/2106.11974), [visibility versus path distinguishability](https://doi.org/10.1103/PhysRevLett.77.2154), [finite-reservoir thermodynamics](https://arxiv.org/abs/1306.4352) and [linear gravitational memory](https://arxiv.org/pdf/1003.3486). This study tests a proposed combination of those ingredients under explicit restrictions. It makes no claim of literature priority.
