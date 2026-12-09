# G259 · Poll, latch and readout energy

The physical meter cost mattered in the energy ledger even where the same latch was read. This control subtracts the meter debit after capture and does not rerun the capture selection with extra energy.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| latch | 48/48 | 6.938894e-18 | 6.9389e-16 |
| free_readout | 32/48 | 0.024 | 2.4 |

## A reading to reproduce

Case **0.78/0/0.4/0.19**, observable **debit**. The separate evaluator gave 0.129, with absolute tolerance 0.01. latch predicted 0.129. free readout predicted 0.105.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
