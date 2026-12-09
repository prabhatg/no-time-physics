# T200 · Local and distant phase clocks on coupled circuits

Both running phase meters responded to the second LC mode on the held return schedule. Turning off charge coupling preserved the isolated calibration and missed the coupled settings.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| coupled | 16/16 | 4.756395e-11 | 4.7564e-09 |
| isolated | 8/16 | 0.05831125 | 5.8311 |

## A reading to reproduce

Case **0.78/0.11/0.72/0.19/0.48**, observable **local_clock_phase**. The separate evaluator gave 1.4376052, with absolute tolerance 0.01. coupled predicted 1.4376052. isolated predicted 1.4959165.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
