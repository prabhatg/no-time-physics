# T206 · Capture at the opposite string endpoint

Full gauge-constrained transport gives endpoint capture probabilities. Some finite-tension settings can still pass a free-transport comparison within tolerance.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| string | 8/8 | 1.518174e-12 | 1.5182e-10 |
| free_endpoints | 5/8 | 0.06899271 | 6.8993 |

## A reading to reproduce

Case **1.83/0.11/0.4/0.19/0.55**, observable **endpoint_capture**. The separate evaluator gave 0.050108422, with absolute tolerance 0.01. string predicted 0.050108422. free endpoints predicted 0.11910113.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
