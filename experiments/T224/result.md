# T224 · Proper phase across a dwell and two moving legs

Averaging speed before applying time dilation loses information about the stationary dwell. Some wrong approximations still pass the chosen phase tolerance.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| invariant | 12/12 | 4.864198e-11 | 4.8642e-09 |
| speed_average | 10/12 | 0.04016489 | 4.0165 |

## A reading to reproduce

Case **0.72/2/0.9**, observable **phase_cycles**. The separate evaluator gave 0.61304626, with absolute tolerance 0.01. invariant predicted 0.61304626. speed average predicted 0.65321115.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
