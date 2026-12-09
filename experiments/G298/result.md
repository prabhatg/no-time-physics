# G298 · Work paid to change the gap and axis

An axis change alters the mean input work even when initial and final gaps are fixed.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| full_work | 8/8 | 4.752893e-12 | 4.7529e-10 |
| commuting | 4/8 | 0.320868 | 32.087 |

## A reading to reproduce

Case **1.7/1.5/1.18**, observable **mean_work**. The separate evaluator gave 0.3981006, with absolute tolerance 0.01. full work predicted 0.3981006. commuting predicted 0.077232633.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
