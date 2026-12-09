# T196 · Which spring resolves the blind wait?

At 0.01 rad the two actual encoder readings recovered 16/32 individual phases. The fast-only and slow-only reductions recovered 4/32 and 14/32. An unavailable or deeply relaxed spring gives a broad interval; here a midpoint pass is an observed error, not a guaranteed certificate.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| dual_spring | 16/32 | 4.454676 | 445.47 |
| fast_only | 4/32 | 4.454676 | 445.47 |
| slow_only | 14/32 | 6.558333 | 655.83 |

## A reading to reproduce

Case **0.78/0/0.4/0.055**, observable **rotor**. The separate evaluator gave 13.116667, with absolute tolerance 0.01. dual spring predicted 8.6619908. fast only predicted 8.6619908. slow only predicted 6.5583333.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
