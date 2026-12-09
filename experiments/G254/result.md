# G254 · Return radar with an inner emitting clock

Predict half the inner clock round-trip reading minus the empty-fixture range. Compare spatial curvature at matched endpoint lapse.

| Model | Within threshold | Maximum absolute error |
|---|---:|---:|
| exterior | 64 / 64 | 1.083539e-07 |
| flat_space | 12 / 64 | 0.8971524 |
| omit_heat | 50 / 64 | 0.06171287 |

## A case to inspect

For setting **0.8-0.6-0.4-5.0-16.0-retained** the radar reading was **-0.006737892**. The exterior rule gave -0.0067377836. The flat space rule gave -0.90389029. The omit heat rule gave 0.016189399.

The [frozen protocol](protocol.md) specifies the units, supplied physics, cases and controls. Exact scores and declared tolerances are in [scores.csv](scores.csv).
