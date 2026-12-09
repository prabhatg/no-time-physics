# T197 · Atom fringe at the latched encounter

The same latch schedule transferred to the in-phase and quadrature atom signals. Making the latch available early changed four components beyond tolerance. The phase law and its kinetic term are given.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| latch | 32/32 | 2.812373e-11 | 2.8124e-09 |
| always_ready | 28/32 | 1.387294 | 138.73 |

## A reading to reproduce

Case **0.78/0.11/0.4/0.19**, observable **imag**. The separate evaluator gave -0.39677115, with absolute tolerance 0.01. latch predicted -0.39677115. always ready predicted 0.99052313.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
