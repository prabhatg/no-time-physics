# G277 · Angular curvature before arrival

The dimensionless angular curvature readout is r² times the spherical sectional curvature. It responds to the mass already inside; assigning the final mass before arrival gives the wrong sign of the change relative to baseline.

| Candidate | Within threshold | Maximum absolute error | Maximum error / tolerance |
|---|---:|---:|---:|
| infall | 8/8 | 4.285697e-12 | 4.2857e-10 |
| final_static | 4/8 | 0.2047619 | 20.476 |

## A reading to reproduce

Case **0.32/0.43/1.8/4.2**, observable **angular_curvature_scaled**. The separate evaluator gave 0.15238095, with absolute tolerance 0.01. infall predicted 0.15238095. final static predicted 0.35714286.

[Frozen design, assumptions and sources](protocol.md) · [All readings and errors](scores.csv) · [Observed data](observations.csv) · [Forecasts](forecast.csv)
