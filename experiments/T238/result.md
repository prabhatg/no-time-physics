# T238 · Phase of a finite-arm round trip

During a finite light flight the wave phase changes. A launch-sampled metric fits just one of sixteen round-trip phase coefficients.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| finite_arm | 16/16 | 1.758083e-11 | 1.7581e-09 |
| instantaneous | 1/16 | 1.884936 | 188.49 |

## A reading to reproduce

Case **1.35/2.3/0/0**, observable **roundtrip_phase_per_strain**. The separate evaluator gave -0.021935998, with absolute tolerance 0.01. finite arm predicted -0.021935998. instantaneous predicted 1.863.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
