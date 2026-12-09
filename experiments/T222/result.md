# T222 · Which event order leaves a durable bit?

Keeping store coherence changed the second-read probability by 0.20745 in each of eight funded and captured order pairs. Dephasing erased the order contrast on every pair.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| coherent_meter | 96/96 | 4.587275e-12 | 4.5873e-10 |
| erase_store | 88/96 | 0.2074508 | 20.745 |

## A reading to reproduce

Case **0.67/0.09/0.38/0.19/0.095/0/0**, observable **durable_click**. The separate evaluator gave 0.10899844, with absolute tolerance 0.01. coherent meter predicted 0.10899844. erase store predicted 0.31644922.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
