# G104 · Polarization from a timed light pulse

Read [the result](result.md), [the frozen protocol](protocol.md) and [the figure](figure.svg). The local clock times one pulse out and back on each preselected arm. A single x-arm fixture sets the amplitude. The remaining arms test the quadrupolar polarization pattern and finite-duration response of two specified metrics.

Run `bash replay.sh` in this directory with the dependencies in [the environment](environment.txt). The script verifies SHA-256 locks, creates a fresh output directory, generates the calibration and predictions, performs 260 pulse round trips, regenerates the figure and checks every recorded CSV against the new copy. The comparison uses 2×10⁻¹² absolute and 10⁻¹² relative tolerance for platform-dependent numeric text; the preregistered scientific thresholds are applied first to the new measurements. The numerical pipeline is deterministic. For the algebraic supplement run `lean formal/Polarization.lean` and `python formal/check_z3.py` with Lean 4.19.0 and Z3 4.13.3.

| File | Role |
|---|---|
| [Protocol hashes](protocol.sha256), [locks](locks.json) | Protocol, cases and inherited inputs frozen first; numerical forecasts, calibration, predictor and direct benchmark frozen before scoring |
| [G92 standards](G92_standards.csv), [cases](cases.csv) | Two actual A/B one-tile return specimens and the arm/trigger list |
| [Calibration generator](calibrate.py), [fixture](calibration.csv), [fit](fit.csv) | Five source-reversal readings on one x arm and fitted amplitudes |
| [Predictor](predict.py), [arm forecast](forecast.csv), [pair forecast](pair_forecast.csv) | Finite wave transfer and competing emission-only response |
| [Benchmark](nullsolve.py), [clock codec](tables.py), [scorer](run.py) | Null-geodesic integration, local phase stamps and threshold calculations |
| [Raw timestamps](raw_timestamps.csv), [arms](observations.csv), [pairs](pair_observations.csv), [checks](checks.csv) | Two integration orders and every scored quantity |
| [Figure script](plot.py), [formal theorem](formal/Polarization.lean), [Z3 query](formal/angular.smt2) | Numerical plot and exact, restricted angular identities |

In `raw_timestamps.csv` the emit/return cycles identify a nearest integer reference tick; the two quadratures resolve its signed fractional part. The evaluator-only turn time, return time and root residual diagnose propagation. Rows with order 48 supply the primary observation. `signed_ticks` is T₀Y*, an antisymmetric extrapolated reading. `positive_shift` and `negative_shift` retain the actual raw changes from flat one-way-out/one-way-back timing at η=+1 and −1.
