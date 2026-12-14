# Verification and research record

From the extracted LAW-0105 directory, with [dependencies](environment.txt) on PATH, run

~~~sh
sha256sum -c MANIFEST.sha256
bash verify.sh
~~~

The verifier copies only sources, initial records, designs and hashes into a fresh directory. [core.sh](core.sh) runs rank, emission, laboratory and state propagation. [inverse.py](inverse.py) independently regenerates the three energy histories. [finish.sh](finish.sh) checks Lean and Z3, re-reads the records and builds the figure. No network is needed. Use a build with enough memory for the largest Chebyshev basis. Floating point and SVG hashes are platform-specific. On different systems compare the physical tolerances and proof results on a separate copy. Preserve the originals.

## Design sequence

Local commits recorded the choices before scoring each stage. Public GitHub counterparts record publication time. The first prediction and the follow-ups have different information available.

| Specification | Published history | What was known |
|---|---|---|
| [Exchange principle](protocol.md) | [305be07](https://github.com/prabhatg/no-time-physics/commit/305be07a7e60e8b55f8d04a195e309a13836be19) | Prior LAW-0104 precision failure |
| [Rotor operators](design.md) | [4b9ed16](https://github.com/prabhatg/no-time-physics/commit/4b9ed166635f02ee7933b48235521643a9942030) | Before the rank results |
| [Kinetic transfer](transport.md) | [15f3940](https://github.com/prabhatg/no-time-physics/commit/15f3940deb89e8756043ad7a1aa952e40ed0fcba) | Primary rank results, before transport scoring |
| [Wider basis and gate](challenge.md) | [1e2d79c](https://github.com/prabhatg/no-time-physics/commit/1e2d79c9e65724d4cf822934e4ee098eba859342) | Forward results |
| [Inverse reader](inverse.md) | [4232615](https://github.com/prabhatg/no-time-physics/commit/4232615e01825f8f231c410bd7e4ebc5767ad668) | Forward and symmetry controls known |

The fixed-profile estimator in scoring.py is exploratory. It was chosen after seeing the noisy fits. The calibration and input distribution inherited from [LAW-0104](https://github.com/prabhatg/no-time-physics/tree/6b5820f10a162cfc5bc8f61093688412593b6c77/campaign/agent-a/studies/LAW-0104) are bundled. No experiments from earlier studies are recounted.

Two implementation stops occurred before the relevant results were produced. The original rank script indexed a scalar during the single-factor contraction. The correction broadcasts that scalar over the sample count. The inherited weak-rate reader indexed histories by visible fraction, which is no longer unique. The new reader uses the case name. [First hashes](locked.sha256) and [transfer hashes](transport.sha256) refer to the originals, retained under rank_frozen.py and rates_frozen.py. The original source names are mapped to the retained names by core.sh before verification. The final manifest hashes both versions.

## Evidence levels

- [Lean source](Transfer.lean) and [kernel output](lean.log) cover 16 results. The path calculus uses arbitrary vertex types, reversible edges and integer additive labels. append, reverse and telescope establish path algebra. cycles, common, reconstruct, uniqueness and calibrated prove the equivalence of closed circulation and a potential on the connected graph and uniqueness at one normalization. upper, sharp and indistinguishable bound the integrated error for arbitrary path lengths. split and switchOff check integer ledger identities. commonUpdate and invisible prove observational agreement for identical updates or identical updates on an invariant subset. nullity checks dimension counting conditional on rank and independent directions. No proof placeholders. The real-log extension is mathematical reasoning outside the kernel.
- [Z3](checks.smt2) uses real polynomial and linear constraints with 20-second limits per query. [Results](solver.log) give ten exclusions, five witnesses and no unknowns. Exclusions include the positive weighted triangle, clock-only mismatch, independently fixed mechanical lapse, stellar compactness, emission energy, gate detuning, total source, pressureless partition, exact-null error and three-edge bound. The witnesses give an extra 0.0105 on the final edge per arriving unit, the factorization 1.1 × 1 versus 1 × 1.1, compensating 1/11 for a unit transfer, the 128-edge uniform step and the two 64-edge error allowances. The gate's work query represents the positive amount needed to close the written balance, opposite to the signed external work for that example. The last path checks use 95,310 millionths as a rounded log ratio. The analytic and simulated estimates use log(1.1).
- Exact finite rank uses product probes seeded with 105 + 17K + 31L + p for prime p. A nonzero projected minor is a certificate of a lower bound. The proof also needs the rotation and disconnected-energy argument in [quantum.md](quantum.md). Neither Python enumeration nor matrix evolution is checked in Lean. The numerical controls are independently implemented within this study. There has been no external replication.
- [Measurement errors](precision.csv) use seed 105. [Inverse trials](inferred.csv) and the paired [exploratory comparison](comparison.csv) use 5105. The Monte Carlo counts are conditional on the stated Gaussian laws. They exclude uncontrolled calibration correlations, detector efficiency and trial-to-trial changes of apparatus.
- The graph and quantum tests use distinct assumptions about work. Cut power in the lattice uses its generator. The gate separately accounts for the switched coupling. No experiment with a finite physical source has yet supplied both energy operators and gravity from the same microscopic law.

## Figure and raw data

[Figure code](figure.py) plots recovered weights from [blind.csv](blind.csv), classification averages over the three histories, gate probabilities from [gate.csv](gate.csv), and potential differences from [metric.csv](metric.csv) at 1,500 inverse Mpc. The first panel uses lines for imposed profiles and circles for recovered weights. The base and dissolving curves nearly coincide in the last panel. [Operator ranks](rank.csv), [detector records](records.csv), [laboratory controls](labs.csv), [transport cases](cases.csv), [nuclei](nuclei.csv) and [metric convergence](hierarchy.csv) provide the remaining tables.
