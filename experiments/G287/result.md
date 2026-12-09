# G287 · A high-boost lithium-ion clock benchmark

A fully calibrated boost identity fits the stored-lithium reference window. Omitting dilation yields sqrt(1−0.338²), far outside the stated ±2.3×10⁻⁹ test window. The laboratory bound is used as published.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| invariant | 1/1 | 0 | 0 |
| no_dilation | 0/1 | 0.05885389 | 2.5589e+07 |

## A reading to reproduce

Case **Li7-storage-ring**, observable **boost_identity**. The published measurement gave 1, with absolute tolerance 2.3e-09. invariant predicted 1. no dilation predicted 0.94114611.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
