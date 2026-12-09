# T239 · Timing between consecutive returned pulses

Consecutive returned pulses interrogate an integral of the varying strain and its change. Instantaneous sampling reproduces four of sixteen within tolerance.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| finite_arm | 16/16 | 4.971662e-12 | 4.9717e-10 |
| instantaneous | 4/16 | 0.9974367 | 99.744 |

## A reading to reproduce

Case **1.35/2.3/0.8/0**, observable **pulse_pair_interval_shift**. The separate evaluator gave 0.011366579, with absolute tolerance 0.01. finite arm predicted 0.011366579. instantaneous predicted -0.98607011.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
