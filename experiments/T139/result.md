# T139 · Equal echo records with different lengths

All six wave-return delays and all six wall-amplitude predictions passed for every span model. A cold speed converted the charged 22-tick return into a length of 11. The mechanical marks were 8.465206 and 8.905061. The single/pair model failed the direct span in all three cooperative cases. One triple record per world brought the complete set within tolerance.

| Preparation | Echo delay | Echo amplitude | Pair-world endpoint | Cooperative endpoint |
|---|---|---|---|---|
| caged | 18.000000 | 0.797806 | 7.144019 | 7.485218 |
| lean | 20.000000 | 0.720721 | 8.034593 | 8.212910 |
| charged | 22.000000 | 0.703744 | 8.465206 | 8.905061 |

## Frozen forecast comparisons

| Forecast | Within 0.01 | Largest error | Preparation | Reading |
|---|---|---|---|---|
| cold speed | 12/18 | 2.534794 | charged / pair | direct_span |
| pair geometry | 15/18 | 0.440315 | charged / cooperative | direct_span |
| three bond geometry | 18/18 | 0.001253 | charged / cooperative | direct_span |

The return is the earliest wall-dependent response, isolated by reversing the wall reflection sign. Its flight times and interface scattering are the same across worlds. Mechanical equilibrium is independently computed by solving the full elastic force balance. The charged span separation is 0.439855, so a single prediction shared by the two worlds has worst-case absolute error at least 0.219928. The path, local wave delays, elastic energy and reference bond unit are supplied. This identifies a geometric ambiguity even with both timing and amplitude information.

The training census accepted 16,425 of 32,768 inverse-oriented exchanges, giving q = 0.50125122 with binomial standard error 0.002762. All predictions use this same calibration. The held target enumerates the finite synthetic apparatus exactly, apart from solver and rounding error. The 0.01 limit is a fixed absolute tolerance in the registered units. Rows from one preparation share calibration and material parameters, so pass counts are descriptive.

[Registered protocol and assumed laws](protocol.md) · [Unrounded-by-report instrument records](raw.csv) · [Frozen numerical predictions](predictions.csv) · [All comparisons](scores.csv) · [Model totals](summary.csv) · [Figure](figure.svg).

The scoped protocol and code freeze was `6ffdcb6bd9968b9d959f1a7b8e1aa410e1f2cca4`. The subsequent numerical forecast commit was `1ddc3ce3800ce2cd8f5971fdddd2ce9cb53469b5`. [Replay instructions and table definitions](README.md).
