# G281 · An opacity ambiguity in flux distance

An explicitly constructed gray transmission law makes flat-coasting flux equal open-coasting flux in every case. A transparent standard rod can disagree while candle flux agrees.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| open_coast | 5/5 | 2.773248e-11 | 2.7732e-09 |
| flat_coast | 0/5 | 0.1413575 | 14.136 |
| flat_attenuated | 5/5 | 2.773248e-11 | 2.7732e-09 |

## A reading to reproduce

Case **0.51**, observable **scaled_flux**. The separate evaluator gave 2.4410248, with absolute tolerance 0.01. open coast predicted 2.4410248. flat coast predicted 2.5823823. flat attenuated predicted 2.4410248.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
