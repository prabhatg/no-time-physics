# G302 · Porting a strain calibration to an unequal arm

Scaling a short-arm response in proportion to length misses the residual phase accumulated by a different light path on fourteen of sixteen settings.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| finite_arm | 16/16 | 4.530487e-12 | 4.5305e-10 |
| instantaneous | 2/16 | 0.9128062 | 91.281 |

## A reading to reproduce

Case **1.35/2.3/0.8/0**, observable **unequal_arm_residual**. The separate evaluator gave 0.91280624, with absolute tolerance 0.01. finite arm predicted 0.91280624. instantaneous predicted 0.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
