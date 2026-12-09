# G275 · Operational radar range across the shell

Round-trip radar measures a null excursion and the receiving clock. Replacing the entire history by the final mass misses the four nonzero-gain ranges.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| infall | 8/8 | 8.251066e-11 | 8.2511e-09 |
| final_static | 4/8 | 0.1592637 | 15.926 |

## A reading to reproduce

Case **0.32/0.43/5.2/4.2**, observable **radar_minus_flat**. The separate evaluator gave 0.098304544, with absolute tolerance 0.01. infall predicted 0.098304544. final static predicted 0.25756821.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
