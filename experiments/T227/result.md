# T227 · Phase carried along a calibrated link

The calibrated link phase lets a local reference compare amplitudes across the two sites. Omitting the scalar term fails the moving-reference comparisons.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| covariant | 24/24 | 1.862979e-11 | 1.863e-09 |
| drop_scalar | 12/24 | 0.1766421 | 17.664 |

## A reading to reproduce

Case **1.31/0.09/0.38/0.19/1.35/0.52**, observable **transported_phase_quadrature**. The separate evaluator gave -0.30682096, with absolute tolerance 0.01. covariant predicted -0.30682096. drop scalar predicted -0.13017889.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
