# T64 · Does the finite clock pair converge to one interval?

The registered common-interval test passed for both steered speeds and failed for both sudden turns. At speed 0.6, eightfold refinement left an error of 0.450298 after a sudden turn and 0.006270 after steering. At speed 0.4 the respective errors were 0.316078 and 0.002431. The threshold was 0.01 with strict decrease at each refinement.

The full-coherence error is the complex-plane distance between the measured two-port coherence and the common-interval prediction. A successful numerical forecast can reproduce a failed physical hypothesis. Only the ideal active steering control met the fixed physical threshold at both nonzero speeds. [Physical pass/fail table](convergence.csv) · [Refinement figure](refinement.svg)

## Comparison

Test T58’s extrapolation at fixed rest phase and fixed endpoint velocity ratio. Score the full complex two-clock coherence, including both bands, against a Lorentz common interval. Register E=|z−exp(i9√(1−v²))|. For each nonzero speed and turn type separately, the universal convergence claim passes only if E decreases at each f=1,2,4,8 and E at f=8 is below 0.01. A failure is a scientific outcome and must remain visible.

A universal finite-resolution clock predicts zero error at every refinement. The maximum absolute forecast error across 24 registered cases was 4.29e-13 complex-coherence error. The largest rival error was 0.504198 in case 21, with observed 0.504198 and rival 0.

## Interpretation

Clock A and clock B ride one tagged carrier on a flat, directed one-dimensional lattice. Each has a vacuum and two occupied spin states. Prepare one shared excitation, (|A+,B0〉+|A0,B+〉)/√2. The material angles at rest are 0.2 and 0.65 radians per layer, inherited from T58. At refinement f divide those angles by f and multiply the total layer count by f. Both clocks visit the same local cells. The finite carrier moves by zero or one site at each layer, reverses at the end mark, and stops at home. Its route, speed pattern, rest angles, direction-dependent momentum tags and initial coherence are supplied. A rest specimen uses a dwell counter. No external oscillator supplies a readout phase; a calibrated, number-conserving exchange analyzer defines the relative X and Y axes. Its band decoders and the work needed to switch direction or actively steer the internal state are ideal apparatus. No free-packet trajectory, mechanical recoil, gravitational source or autonomous carrier drive is derived.

[Pre-scoring protocol](protocol.md) · [Forecast](forecast.csv) · [Raw readings](observations.csv) · [Case errors](checks.csv) · [Figure](figure.svg) · [Replay](README.md)
