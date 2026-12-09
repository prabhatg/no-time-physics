# T225 · Complex return in a four-link gauge ring

A time-dependent site-phase convention requires the scalar connection term. Dropping it changes return coherence even though it is supposed to describe the same physical ring.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| covariant | 48/48 | 2.879696e-11 | 2.8797e-09 |
| drop_scalar | 26/48 | 0.4783613 | 47.836 |

## A reading to reproduce

Case **1.31/0.09/0.38/0.19/1.35/0.52**, observable **local_return_imag**. The separate evaluator gave 2.5089635e-12, with absolute tolerance 0.01. covariant predicted 3.0531133e-16. drop scalar predicted 0.47836127.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
