# T243 · Differential arrival time under a mass sheet

A mass sheet rescales the model arrival-time difference on all four non-unit-sheet settings.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| mass_sheet | 6/6 | 1.110223e-16 | 1.1102e-14 |
| fixed_lens | 2/6 | 0.336 | 33.6 |

## A reading to reproduce

Case **0.6/0.72**, observable **image_time_delay**. The separate evaluator gave 0.864, with absolute tolerance 0.01. mass sheet predicted 0.864. fixed lens predicted 1.2.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
