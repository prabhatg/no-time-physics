# T223 · Home and traveler clock deficit

Integrating the two segment norms predicts the traveler deficit against the home clock. No-dilation passes the stationary controls only.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| invariant | 12/12 | 4.700329e-11 | 4.7003e-09 |
| no_dilation | 4/12 | 1.700144 | 170.01 |

## A reading to reproduce

Case **0.72/2/0**, observable **home_minus_traveler**. The separate evaluator gave 1.7001441, with absolute tolerance 0.01. invariant predicted 1.7001441. no dilation predicted 0.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
