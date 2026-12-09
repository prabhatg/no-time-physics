# T212 · Visibility loss from stochastic exposure

An occupation meter dephases even with the same mean exposure. Assigning every trajectory that mean produces unit visibility, missing all eight measured visibilities.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| exclusion | 8/8 | 3.291256e-12 | 3.2913e-10 |
| mean_phase | 0/8 | 0.4376243 | 43.762 |

## A reading to reproduce

Case **1.83/0.11/0.4/0.19/0**, observable **interference_visibility**. The separate evaluator gave 0.56237568, with absolute tolerance 0.01. exclusion predicted 0.56237568. mean phase predicted 1.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
