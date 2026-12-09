# G444 · Finite aperture return after a two-medium traversal

Count final probability landing within six independently marked cells of the launch site after two successive localized scattering programs.

## Registered tests

Finite transported probability crosses the aperture. The competing rule is specified as follows. The launch density stays inside the mask at its calibrated initial fraction. Both receive the control in case-0. Primary outcome is the signed reading in probability inside 13 marked cells. The favored forecast fails on any readable held-out case exceeding 0.01 in absolute error. The same criterion scores the rival. A 0.01-unit shift is the minimum registered separation, well above the numerical precision. Report signed prediction minus observation and both forecasts on all cases. Calibration and symmetry cases are retained. With no measured data there are no laboratory error bars or estimated frequencies.

A spatially fixed position mask reads the final probability by summing both directions. The analytic numbers are ensemble probabilities.

## Construction, benchmark and calibration

A site rotates a right/left spinor and sends the two outgoing amplitudes to adjacent sites. A separate arm label supports a final balanced interference measurement. The forward evaluator uses position-space updates, whereas the forecast uses Cayley–Hamilton powers for each Fourier mode.

Unitary interference and probability conservation on a finite periodic Hilbert space. Independent spectral and local updates approximate no continuous medium.

At zero updates the arms coincide, yielding unity visibility and zero signed y. The marked centroid equals its launch value. The mask includes 13 marked sites; the exact Gaussian baseline is recorded in forecasts. The design JSON supplies all launch settings and the forecast CSV gives genuinely held-out predictions before the independent evaluation. Every case is deterministic. The control uses the exact null, or a fixed baseline response where applicable. A signed reversal or changed preparation and a positive response are included as applicable.

The simulator supplies a periodic 1+1 lattice of 192 sites, a global update count, synchronized scattering and shifts, unit mark spacing, c_lattice=1 and a dimensionless specified coin rotation in radians, equivalent to fixing the action-to-phase conversion. There is no dynamical metric, G or experimentally measured value of ℏ. Initial coherent Gaussian envelope, direction spinor, relay durations, analyzers and aperture are supplied.

## Issuance and missing records

The communication link consumes one route hop per readout update. Return routes, per-run deadlines and finite record capacity are prescribed independently of the value to be read. Two records are required to store the result. The last two issued cases exercise missed return and capacity exhaustion. These are constructed detection controls and do not estimate a physical loss probability. The simulator maintains all eight issued rows and the two numeric predictions even when the reader lacks an outcome.

## Selection and falsification

B141 T379 found a 0.0666147 difference in rest-normalized phases at equal group speed. Those records needed a reference coherent at successive sites. The present follow-up replaces that idealization by two finite packets and tests whether integral phase counts survive unresolved material and position records.

All independent evaluator code was frozen here alongside numeric forecasts, prior to any call to its measurement branch. To overturn the candidate transfer within this model, reproduce an above-threshold readable case using the registered transducer and calibration. Moving to physical clocks would also require independent verification of their microscopic coupling and the assumed propagation and scales.

## Replay

Run `sh replay.sh` from this directory. It recreates every file named in replay-targets.txt. See environment.txt.
