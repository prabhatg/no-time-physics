# Reproduce LAW-0102

Extract the ZIP and run **bash verify.sh** inside LAW-0102 with the [recorded environment](environment.txt). Lean must be on PATH. The script hashes the archive contents, creates a fresh temporary directory, copies only sources, inputs and documentation, rebuilds results and rechecks the hashes. No network, random seeds or external data downloads are needed. Byte equality depends on the numerical libraries and machine. No C++ compilation or high precision shift test is used in this study. The inherited production and flux files provide constants and calibration. The unchanged growth script is background reference only and its historical standalone inputs are not needed by the replay.

## Order and record

The local protocol commits preceded their corresponding calculations. Public commits reproduce the same trees. Public upload times need not be calculation times. The extensions were designed after seeing earlier results, as indicated. No independent peer review is implied.

| Question | Public snapshot | Evaluator and record |
|---|---|---|
| [Primary](protocol.md) | [c7d4f7c local](https://github.com/prabhatg/no-time-physics/commit/83c8e3151e94e2db066342e0a7e20311628461e4) | [Sparse and dense](membrane.py), [log](membrane.log) |
| [Continuous geometry](continuum.md) and [hot branch](plasma.md) | [99a7b20 local](https://github.com/prabhatg/no-time-physics/commit/f9968f969e5ce691e8589ff45990e758382a52d1) | [Galerkin](cavity.py), [relic](relic.py), [audit](audit.log) |
| [Preparation](preparation.md) | [310e93d local](https://github.com/prabhatg/no-time-physics/commit/1f9bf5a1ca2248ccf7944059f16d7b7c8166daac) | [Pulse](prepare.py), [angular transport](transport.py) |
| [Single trajectory](rival.md) | [eacefef local](https://github.com/prabhatg/no-time-physics/commit/6c278f81650a808f14ce1f9d9f59060eb8b5e8e9) | [Audit](audit.py), [grid](rivals.csv), [exploratory tails](tail.py), [bin minima](wide.csv) |
| [Weak repair](weak.md) | [3f892a5 local](https://github.com/prabhatg/no-time-physics/commit/170ed4a23e6927f45572708b52c200dd1a7414fb) | [Rates](weak.py), [checks](weak.log) |

The wide scan stores minima in consecutive 100-node groups, omitting the last endpoint from the plotted groups only. The bound uses all nodes. The four panels in [the figure](results.svg) use cavity, wide, bath and response CSV files in that order. The 12-mode comparison is a difference of normalized expectations, not a precision forecast for a real device. CSV labels are defined in the corresponding input protocols and [mechanism](mechanism.md) or [particle report](particles.md).

## Formal scope

[Lean](Wall.lean) and [axioms](lean.log) cover 12 results. They establish interface neutrality, lifted label uniqueness, offset arithmetic, blindness for disjoint supports, the path length bound and cut, two scalar quadrature identities, conditional rank exclusion and the interpolation implication. Integer polynomial identities apply to common-unit encodings. Matrix spectral decomposition, continuous analysis, numerical inputs and the gravitational model are not kernel verified.

[Z3](checks.smt2) and [outputs](solver.log) have ten unsatisfiable exceptions and three satisfiable witnesses. The witnesses are the 0 to −1 offset compensation replayed in the integer case, the path 0,1,2,3,4 of the pulse and the two diagonal changes −.0513865402 and −1.08124248 eV² replayed in the flavor audit. The last two exclusions take conservative rounded numerical bounds as hypotheses. No unknowns, timeouts or unresolved theorem holes. The method assumes the two matrix interlacing alternatives justified in the particle report. Neither solver establishes the physical truth of those models.
