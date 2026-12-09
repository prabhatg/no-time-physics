# T220 · Two local reads of the return memory

The bank-gated detector predicts readiness, the later one-bit read and the joint probability of two one reads in all issued settings, including misses.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| paid | 288/288 | 4.587275e-12 | 4.5873e-10 |
| free_detector | 240/288 | 1 | 100 |

## A reading to reproduce

Case **0.67/0.09/0.38/0.19/0.037/0/0**, observable **ready**. The separate evaluator gave 0, with absolute tolerance 0.01. paid predicted 0. free detector predicted 1.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
