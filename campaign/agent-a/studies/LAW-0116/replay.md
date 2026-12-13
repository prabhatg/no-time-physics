# Reproducing LAW-0116

Extract the ZIP and run **bash verify.sh** in LAW-0116 with the [recorded environment](environment.txt). It verifies every manifest entry, copies only inputs, sources, documentation and checksums into a temporary directory, then runs [simulate.sh](simulate.sh) and verifies the regenerated files. Python uses one numerical thread. No downloads, random sampling or repository checkout are required. The archive hash and clean replay log sit beside the ZIP. Cross-study links in the text refer to the repository.

The manifest tests byte identity on the recorded system. On another platform, BLAS, fonts, compiler messages and last digits may differ. Inspect all changes. Require the original solver classifications and assertions, use the numerical tolerances in the designs, and compare the tables before interpreting a plot. No simulated numerical error is a laboratory uncertainty.

## Sequence of decisions

- [Initial principle and protocol](https://github.com/prabhatg/no-time-physics/commit/4f079665dd25f815285963d761f82072a07d7dc2) follow LAW-0115 at 6f691bc220d5d6015caf6bad2cb9323bf9d854f0. [Protocol](protocol.md) and [principle](principle.md) have their original hashes.
- [Controls](controls.md) were saved locally with the dispersion scores before the other simulations. [This upload](https://github.com/prabhatg/no-time-physics/commit/23175d667a5476325377371a4a119bbf6f5a5992) recovered that checkpoint after interruption. Its GitHub timestamp is later than the local runs. The tighter kinetic budget, tag threshold and LAW-0115 correction are retrospective.
- [Echo plan](https://github.com/prabhatg/no-time-physics/commit/38567a90af70955200c4194c71febea160f912c1) followed inspection of the two EH flux and clock records. The two-arm computation is new. Reproducing the earlier tables is a replay. All results are calculations in model units.

## What to inspect

| Generator | Output and checks |
|---|---|
| [kernel.py](kernel.py) | [Self response](self.csv) for unequal loads and [separated response](cross.csv) for balanced devices. Compare the subtracted integrals at five cutoffs with the full integrand locally and a spatial Green function at separations 4 and 5. The local comparison shares quadrature. The spatial calculation uses a separate convolution. K=288 is the finest cutoff. |
| [motion.py](motion.py) | [Steady probes](driven.csv), [six releases](release.csv), [fine trajectories](history.csv). Two modes and one hidden oscillator plus up to 14,400 bath modes. The peak is taken on the full integration grid, the trace every .25. The Schur complement and mixed energy are retained. |
| [instruments.py](instruments.py) | [Sky and clock readings](directions.csv), [signed pair powers](pairs.csv), [shear and finite light legs](shear.csv). Forward and back are unprojected profile samples at extreme quadrature nodes. The axial radiated intensity itself vanishes on the axis. |
| [quantum.py](quantum.py) | [Phase, work and noise integrals](phase.csv) and [540 state tests](records.csv). Select ref=3 for the highest cutoff and resolution. Compare frequency and compact-delay integrals. The vacuumPorts label indicates no extra local leakage, even when thermal=.1. The minimum eigenvalue uses the full partial transpose. The determinant gives an independent sign check away from rounding. |
| [bounds.py](bounds.py) | [Critical amplitude overlaps](threshold.csv) and [reversible work limits](capacity.csv). Infinity means no physical overlap suffices. The force and energy bounds do not model how a controller achieves coherent return. |
| [echoes.py](echoes.py) | [216 polygon calculations](echoes.csv) and [convergence](echoes.log). The zero-amplitude scaled column uses zero by convention. Blank extrapolations have only one resolution. Richardson extrapolation removes the leading inverse-square polygon error. [Echo figure](echo_plot.py) uses the same flight solver. |
| [correction.py](correction.py) | [Input](optics115.input) matches the earlier optics.csv manifest hash. Reintegrate each signed rod against the propagation phase with a 48-node rule, form the two-dimensional transverse metric, and compare all five corrected columns to twice their predecessors. [Residuals](correction.log) are scaled by spring modulus times displacement divided by range to avoid relative errors at cancellations. |
| [audit.py](audit.py) | [Audit](audit.log) checks model matrices, refinements, optical normalization, power, sign, energy, witnesses, pulse and record gates. [Summary figure](plot.py) uses the spatial response, hidden pole law, fine history and vacuum rows at separation 4. |

## Formal scope

[Response.lean](Response.lean) checks nine statements with integer arithmetic. They are divide and twoMoments for the subtractions, interference, unique for a linear polynomial, poleBound and mixture for cleared rational poles and finite nonnegative weights, front for a finite sum, crossEnergy for the mixed midpoint term, and oddBlock for a determinant inequality. [Echo.lean](Echo.lean) checks reverseEdges, determinant, magnitude and missingSign. The last assumes equal records and proves that no decoder of those records can return the two distinct signed values. Equal physical readings are established separately. [Response axioms](lean.log) and [echo axioms](echo-lean.log) list all dependencies. A first proof of magnitude needed explicit signed multiplication rewrites. No placeholder remains.

[Z3](check.smt2) checks polynomial and rational constraints over reals. Queries 1–4, 8–11, 13 and 14 are unsatisfiable. The last is a positive common scaling check only. Queries 5–7 yield the two test poles and the out-of-gap rival. Query 12 gives unit amplitudes with opposite signs at identical isolated power. The audit checks the pole ratios and the interference sign with physical spectra. [Output](solver.log). [Echo queries](echo.smt2) 15 and 16 exclude a changed leading determinant under common phase rotation and a shared signed result for opposite nonzero quadratures. [Output](echo-solver.log).

These checks do not formalize continuum limits, the stress model, Gaussian quantization, operational clock accuracy or laboratory feasibility. The numerical checks are separate implementations within the project, with no independent experimental replication.
