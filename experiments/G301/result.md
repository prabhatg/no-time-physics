# G301 · Polarization on a diagonal arm

A rotated arm probes a different polarization projection. Some near-null responses still agree even under an incorrect instantaneous law.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| finite_arm | 16/16 | 2.781164e-12 | 2.7812e-10 |
| instantaneous | 9/16 | 0.8182943 | 81.829 |

## A reading to reproduce

Case **1.35/2.3/0/0.39**, observable **diagonal_arm_per_strain**. The separate evaluator gave -0.0095229234, with absolute tolerance 0.01. finite arm predicted -0.0095229234. instantaneous predicted 0.80877133.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
