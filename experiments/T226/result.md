# T226 · Interference at the opposite node

Changing the loop flux changes detection probability on the opposite site in all applied-field cases.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| covariant | 24/24 | 2.0104e-11 | 2.0104e-09 |
| zero_flux | 12/24 | 0.4548748 | 45.487 |

## A reading to reproduce

Case **2.04/0.09/0.38/0.19/1.35/0.52**, observable **opposite_click**. The separate evaluator gave 0.46658986, with absolute tolerance 0.01. covariant predicted 0.46658986. zero flux predicted 0.92146464.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
