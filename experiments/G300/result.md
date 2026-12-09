# G300 · Differential radar lengths

The full differential radar response separates flux history along both arms from a local snapshot in all cases of this suite.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| finite_arm | 16/16 | 3.261591e-11 | 3.2616e-09 |
| instantaneous | 0/16 | 2.327081 | 232.71 |

## A reading to reproduce

Case **1.35/2.3/0/0**, observable **differential_radar_per_strain**. The separate evaluator gave -0.027081479, with absolute tolerance 0.01. finite arm predicted -0.027081479. instantaneous predicted 2.3.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
