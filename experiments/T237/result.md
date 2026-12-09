# T237 · Exponential work average under a quench

Replacing the exponential average by the exponential of mean work fails six of eight preparations. The correct exponential average equals the partition-function ratio on all eight.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| full_work | 8/8 | 3.895617e-11 | 3.8956e-09 |
| mean_only | 2/8 | 0.4033 | 40.33 |

## A reading to reproduce

Case **1.7/1.5/1.18**, observable **Jarzynski_factor**. The separate evaluator gave 0.9115555, with absolute tolerance 0.01. full work predicted 0.9115555. mean only predicted 0.50825549.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
