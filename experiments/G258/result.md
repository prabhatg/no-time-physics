# G258 · Carriage displacement and mirror range

An independent static rod scale predicts the released carriage mark and the moving mirror's coordinate separation. Both depend on fixture geometry; they are not operational radar timestamps.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| latch | 32/32 | 4.292322e-11 | 4.2923e-09 |
| always_ready | 29/32 | 0.2640552 | 26.406 |

## A reading to reproduce

Case **0.78/0.11/0.4/0.19**, observable **carriage_mark**. The separate evaluator gave 1.1841593, with absolute tolerance 0.01. latch predicted 1.1841593. always ready predicted 1.4482145.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
