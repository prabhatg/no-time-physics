# G265 · Single-phonon sideband yield

The first sideband depends on the final number displacement, with probability n exp(−n). Equal intensity budgets from two kicks need not give equal sideband yields.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| coherent_recoil | 16/16 | 4.651723e-12 | 4.6517e-10 |
| incoherent_kicks | 9/16 | 0.3596946 | 35.969 |

## A reading to reproduce

Case **0.78/0.11/0.4/0.19/0.65/1**, observable **one_phonon**. The separate evaluator gave 0.0032814161, with absolute tolerance 0.01. coherent recoil predicted 0.0032814161. incoherent kicks predicted 0.36297597.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
