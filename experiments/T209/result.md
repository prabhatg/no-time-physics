# T209 · Can conversion probability recover layer order?

All pure-flavor conversion probabilities survived reversing the two complete real layers. Reversal transposes the propagator, and the off-diagonal magnitudes of a two-state unitary agree. The probability alone cannot recover order in this experiment.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| layers | 16/16 | 4.592549e-12 | 4.5925e-10 |
| reverse_order | 16/16 | 4.592549e-12 | 4.5925e-10 |

## A reading to reproduce

Case **0.78/0.11/0.72/0.19/0.72/1.3**, observable **flavor_probability**. The separate evaluator gave 0.77915133, with absolute tolerance 0.01. layers predicted 0.77915133. reverse order predicted 0.77915133.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
