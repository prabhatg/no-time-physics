# G253 · Radial distance on a static slice

Predict the signed difference between proper radial rod length and the calibrated empty-fixture separation.

| Model | Within threshold | Maximum absolute error |
|---|---:|---:|
| exterior | 64 / 64 | 5.372721e-08 |
| flat_space | 12 / 64 | 0.9650374 |
| omit_heat | 48 / 64 | 0.2397511 |

## A case to inspect

For setting **0.8-0.6-0.4-5.0-16.0-retained** the rod reading was **0.96503745**. The exterior rule gave 0.9650375. The flat space rule gave 0. The omit heat rule gave 0.72528636.

The [frozen protocol](protocol.md) specifies the units, supplied physics, cases and controls. Exact scores and declared tolerances are in [scores.csv](scores.csv).
