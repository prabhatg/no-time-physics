# G201 · Equilibrium geometry of a finite material rod

Pair calibration passed all twelve pair-world rows. In the cooperative world, only the three compliances passed. The added three-bond mark predicted all 24 stationary means, variances, loaded extents and compliances. Charged rods with equal curvature and compliance had mean spans separated by 0.328205.

| Preparation | World | Mean span | Variance | Loaded span | Compliance |
|---|---|---|---|---|---|
| caged | pair | 7.114286 | 0.035510 | 8.314286 | 15.000000 |
| caged | cooperative | 7.408163 | 0.234627 | 8.608163 | 15.000000 |
| lean | pair | 8.042105 | 0.036648 | 9.322105 | 16.000000 |
| lean | cooperative | 8.231579 | 0.212161 | 9.511579 | 16.000000 |
| charged | pair | 8.410256 | 0.042202 | 9.930256 | 19.000000 |
| charged | cooperative | 8.738462 | 0.296982 | 10.258462 | 19.000000 |

## Frozen forecast comparisons

| Forecast | Within 0.01 | Largest error | Preparation | Reading |
|---|---|---|---|---|
| pair geometry | 15/24 | 0.328507 | charged / cooperative | loaded_span |
| three bond geometry | 24/24 | 0.000717 | charged / cooperative | loaded_span |

The two worlds share the same force gradients about their relaxed positions and the same battery physics. Single/pair spans and unloaded harmonic spectra therefore cannot select between them. At the charged preparation a shared estimate of the stationary span has worst-case error at least 0.164103. These results assume an anchored Euclidean chain, a specified spring standard and a stationary distribution in each shell. They derive material-dependent endpoint readings within that construction. The extra triple mark fixes one geometry coefficient. Across 180 recorded preparation/world/state rows, the largest single-state stationarity residual was 3.47e-18.

The training census accepted 16,425 of 32,768 inverse-oriented exchanges, giving q = 0.50125122 with binomial standard error 0.002762. All predictions use this same calibration. The held target enumerates the finite synthetic apparatus exactly, apart from solver and rounding error. The 0.01 limit is a fixed absolute tolerance in the registered units. Rows from one preparation share calibration and material parameters, so pass counts are descriptive.

[Registered protocol and assumed laws](protocol.md) · [Unrounded-by-report instrument records](raw.csv) · [Frozen numerical predictions](predictions.csv) · [All comparisons](scores.csv) · [Model totals](summary.csv) · [Figure](figure.svg).

The scoped protocol and code freeze was `e32495e3f46f77c4522b83d129f614a2857991d6`. The subsequent numerical forecast commit was `67a26a366e11bf0c0f5f47ef417ce3218ddece66`. [Replay instructions and table definitions](README.md).
