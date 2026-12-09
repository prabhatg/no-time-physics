# G264 · Electrode impulse from the field difference

The meter integrates the electrode field difference. The isolated circuit cannot infer that impulse from its own calibrated oscillation period.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| coupled | 8/8 | 7.581846e-11 | 7.5818e-09 |
| isolated | 4/8 | 0.5301022 | 53.01 |

## A reading to reproduce

Case **0.78/0.11/0.72/0.19/0.48**, observable **test_mass_impulse**. The separate evaluator gave 0.45337913, with absolute tolerance 0.01. coupled predicted 0.45337913. isolated predicted 0.98348137.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
