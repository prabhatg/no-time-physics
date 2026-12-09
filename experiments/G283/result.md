# G283 · A separate carriage mark on a missed return

Assuming every trial stops at the first possible encounter changes the separately read carriage mark on 60/96 rows. Multiple order rows share the same geometry.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| paid | 96/96 | 4.137135e-11 | 4.1371e-09 |
| assume_capture | 36/96 | 0.6727545 | 67.275 |

## A reading to reproduce

Case **0.67/0.09/0.38/0.055/0.037/0/0**, observable **independent_mark**. The separate evaluator gave 0.70995506, with absolute tolerance 0.01. paid predicted 0.70995506. assume capture predicted 1.3827095.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
