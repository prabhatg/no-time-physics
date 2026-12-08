# G212 · A finite calorimeter reaches both blocking conditions

The registered positive tests both activated. On the initially full device, attempts to release heat with no empty cell occurred 0.545125 times per launch. On the initially empty device, attempted breakups with no charged cell occurred 1.240455 times. A single launch can encounter the same blocked condition more than once. The finite selector passed all 26 heat, work, blockage and information comparisons.

| Preparation | Pump in | Pump out | Net heat | Final U | Full blocks | Empty blocks | Wrong address |
|---|---|---|---|---|---|---|---|
| full_bridge | 0.004898 | 0.961099 | -0.088929 | 0.954870 | 0.545125 | 0.025724 | 0.233251 |
| empty_split | 0.953333 | 0.634100 | 0.109096 | 0.428329 | 0.000000 | 1.240455 | 0.576335 |

## Frozen numerical forecasts

| Model | Passed | Worst absolute error | Preparation and reading |
|---|---|---|---|
| Addressed finite battery | 26 / 26 | 0.005203 | empty_split · heat_out |
| Uniform selector | 3 / 26 | 0.333162 | empty_split · address_miss |

The final material–battery correlations measured 0.700308 and 0.286546 nats. The thermal subsystem and battery change state by the end of the external electrode cycle. Its supplied and recovered work are recorded separately. Net heat is the difference of the two gross binding-heat flows. Conservation uses ΔU = W_in − W_out + Q. The sole zero global-block result was a release into a completely full battery on the initially empty split device. A wrong addressed cell is counted separately when the other cell remains available. No temperature, erasure protocol or entropy-production bound was measured.

The common labelled census measured address alignment 0.7985077 ± 0.0015669 and the conditional breakup acceptance 0.5963440 ± 0.0019165 (one binomial standard error each). The held targets are finite synthetic ensemble means. They were computed by explicit address and orientation enumeration. The 0.01 acceptance threshold uses the registered absolute units. The scores share calibration and instrument histories.

[Assumptions and comparator definitions](protocol.md) · [Raw instrument records](raw.csv) · [Numerical forecasts](predictions.csv) · [All comparisons](scores.csv) · [Figure](figure.svg).

The scoped protocol/code commit was `194fb4f17aabaa893c2d76388f32150ee195909d` and the numerical forecast commit was `f1bbef737231db66573237acae13f1a9c5308b9c`. [Deterministic replay instructions](README.md).
