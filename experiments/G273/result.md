# G273 · Signed energy transport into the right bath

The signed right-reservoir exchange counts both entries and exits. Some disconnected predictions still lie within tolerance; the full chain predicts all eight.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| exclusion | 8/8 | 3.402695e-12 | 3.4027e-10 |
| independent_sites | 3/8 | 0.4097828 | 40.978 |

## A reading to reproduce

Case **1.83/0.11/0.4/0.19/0.36**, observable **signed_right_bath_energy**. The separate evaluator gave 0.27207451, with absolute tolerance 0.01. exclusion predicted 0.27207451. independent sites predicted -0.13770833.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
