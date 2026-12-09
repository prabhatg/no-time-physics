# G274 · Two-site occupancy under exclusion

Factorizing the neighbors into their separate occupancy means loses the correlations caused by a hard-core driven chain on five of eight preparations.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| exclusion | 8/8 | 3.971712e-12 | 3.9717e-10 |
| factorized_pair | 3/8 | 0.05699979 | 5.7 |

## A reading to reproduce

Case **0.78/0.11/0.72/0.19/0.36**, observable **neighbor_joint_occupancy**. The separate evaluator gave 0.20061623, with absolute tolerance 0.01. exclusion predicted 0.20061623. factorized pair predicted 0.25761602.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
