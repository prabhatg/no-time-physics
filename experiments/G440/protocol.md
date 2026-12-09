# G440 · Marked displacement per ordered collision at fixed carrier

Launch a homogeneous positive-band beam with controlled signed grating momentum. Infer centroid displacement from total right-moving minus left-moving marked currents over forty updates.

## Registered tests

The derivative of the exact lattice quasienergy predicts signed transport. The competing rule is specified as follows. The continuum relativistic velocity with the same calibrated rest mass predicts the displacement. Both receive the control in case-0. Primary outcome is the signed reading in marked cells. The favored forecast fails on any readable held-out case exceeding 0.01 in absolute error. The same criterion scores the rival. A 0.01-unit shift is the minimum registered separation, well above the numerical precision. Report signed prediction minus observation and both forecasts on all cases. Calibration and symmetry cases are retained. With no measured data there are no laboratory error bars or estimated frequencies.

Flux counter resolves left/right occupations downstream of each coin. A rigid bench separately assigns one length unit per cell. A plane-wave current is read, without claiming a localized tip.

## Construction, benchmark and calibration

Local current is the post-collision right occupation minus left occupation. The phase comparator removes the sampled spatial carrier phase kΔx. For momentum transfer the source flux and the Hooke spring law are prescribed.

Relativistic continuum point-clock rate sqrt(1−v²), compared only as a theoretical benchmark; lattice dispersion is obtained directly from the one-step unitary. For background see F. Strauch, Phys. Rev. A 73, 054302 (2006), https://doi.org/10.1103/PhysRevA.73.054302.

A rest coin has phase advance 0.25 or 0.8 rad/update. The unstrained four-spring bar spans 4 marks and extends 1 mark under one unit of static force. Rays take one update per marked cell. The design JSON supplies all launch settings and the forecast CSV gives genuinely held-out predictions before the independent evaluation. Every case is deterministic. The control uses the exact null, or a fixed baseline response where applicable. A signed reversal or changed preparation and a positive response are included as applicable.

The hidden evaluator uses a 1+1 periodic homogeneous lattice or its Bloch representation, synchronous ordered updates, one site and one update as length and time, and limiting signal speed one. The unitary is a conditional right/left shift following exp(−i θ σx). Angles in radians; the positive branch has cos ω = cos θ cos k. The continuum mirror comparison supplies Minkowski signature (−,+), c=1, phase-coherent ideal turnarounds and Lorentz contraction. Mass/rest phase conversion is a calibration, and momentum-to-grating coupling uses ℏ=1. No dynamical gravity or dimensional G is used. Plane-wave currents are ideal ensemble readings; the mirror and plane-wave programs prescribe a shared path with no finite rendezvous-packet width.

## Issuance and missing records

The communication link consumes one route hop per readout update. Return routes, per-run deadlines and finite record capacity are prescribed independently of the value to be read. Two records are required to store the result. The last two issued cases exercise missed return and capacity exhaustion. These are constructed detection controls and do not estimate a physical loss probability. The simulator maintains all eight issued rows and the two numeric predictions even when the reader lacks an outcome.

## Selection and falsification

B137 tied its optical and matter benchmarks to supplied geometry and calibration. This parallel study tests whether a pair of microscopic coins forces a common clock rate on held-out paths. The named B141 studies were specified independently of the heat-partition program in B138–B140.

All independent evaluator code was frozen here alongside numeric forecasts, prior to any call to its measurement branch. To overturn the candidate transfer within this model, reproduce an above-threshold readable case using the registered transducer and calibration. Moving to physical clocks would also require independent verification of their microscopic coupling and the assumed propagation and scales.

## Replay

Run `sh replay.sh` from this directory. It recreates every file named in replay-targets.txt. See environment.txt.
