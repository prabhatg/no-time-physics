# T219 · Expansion drift at matched recession history

Both open and flat coasting have zero redshift drift at equal H(z). This is a simulated symmetry control and supplies no independent curvature measurement.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| open_coast | 5/5 | 0 | 0 |
| flat_coast | 5/5 | 0 | 0 |
| flat_LCDM | 0/5 | 0.2398174 | 23.982 |

## A reading to reproduce

Case **0.51**, observable **redshift_drift_over_H0**. The separate evaluator gave 0, with absolute tolerance 0.01. open coast predicted 0. flat coast predicted 0. flat LCDM predicted 0.19360899.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
