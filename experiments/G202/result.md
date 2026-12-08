# G202 · Finite heat and charge in the same clock material

The calibrated finite chain passed all 12 battery tests. Holding the initial charge fraction fixed missed nine. The held battery gained energy in the lean preparation and supplied energy in the other two. The largest rival error was 0.796507 binding-energy units for the charged preparation’s net heat.

| Preparation | Net battery heat | Charged-cell probability | Heat variance | Capacity blocks |
|---|---|---|---|---|
| caged | -0.445659 | 0.388585 | 0.275693 | 0.000000 |
| lean | 1.241694 | 0.413898 | 0.294278 | 0.000000 |
| charged | -1.099412 | 0.725147 | 0.376433 | 0.000000 |

## Frozen forecast comparisons

| Forecast | Within 0.01 | Largest error | Preparation | Reading |
|---|---|---|---|---|
| finite | 12/12 | 0.001312 | charged / standard | bath_heat |
| fixed reservoir | 3/12 | 0.796507 | charged / standard | bath_heat |

Every address-level branch verified conservation of occupied cells minus formed hot pairs. All three preparations gave zero probability for an attempted exchange with no suitable cell anywhere in the battery. Those three null block rows are the only successes of the fixed-reservoir model. The data therefore distinguish depletion through mean charge and heat fluctuations, while a positive test for a completely blocked exchange remains open. The “charge” here counts occupied binary battery cells. A Maxwell field and electrical capacitance are outside this instrument.

The training census accepted 16,425 of 32,768 inverse-oriented exchanges, giving q = 0.50125122 with binomial standard error 0.002762. All predictions use this same calibration. The held target enumerates the finite synthetic apparatus exactly, apart from solver and rounding error. The 0.01 limit is a fixed absolute tolerance in the registered units. Rows from one preparation share calibration and material parameters, so pass counts are descriptive.

[Registered protocol and assumed laws](protocol.md) · [Unrounded-by-report instrument records](raw.csv) · [Frozen numerical predictions](predictions.csv) · [All comparisons](scores.csv) · [Model totals](summary.csv) · [Figure](figure.svg).

The scoped protocol and code freeze was `89a94e66b6b70a483dca41d94618d6223dd1caa6`. The subsequent numerical forecast commit was `97ba31f78d0e9ab54af000d58ea0b603f187fd27`. [Replay instructions and table definitions](README.md).
