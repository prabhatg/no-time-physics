# G284 · Work and capture budget per launch

The free-readout comparator misses 48 of the 192 budget/capture readings. Captured and missed preparations are both in the issued-launch denominator.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| paid | 192/192 | 0 | 0 |
| free_detector | 144/192 | 0.094 | 9.4 |

## A reading to reproduce

Case **0.67/0.09/0.38/0.19/0.095/0/0**, observable **readout_work**. The separate evaluator gave 0.094, with absolute tolerance 0.01. paid predicted 0.094. free detector predicted 0.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
