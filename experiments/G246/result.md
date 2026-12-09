# G246 · An independent spring mark at return

Predict displacement in rod pitches using a calibrated spring under the thermal load. A delayed front or a timeout changes the final mark.

| Model | Within threshold | Maximum absolute error |
|---|---:|---:|
| directional | 24 / 24 | 4.773265e-14 |
| instant_heat | 0 / 24 | 0.06167372 |
| no_receiver_work | 24 / 24 | 4.773265e-14 |

## A case to inspect

For setting **L2.35-bank0.75-vent0.46-fault0** the rod reading was **0**. The directional rule gave 0. The instant heat rule gave 0.061673721. The no receiver work rule gave 0.

The [frozen protocol](protocol.md) specifies the units, supplied physics, cases and controls. Exact scores and declared tolerances are in [scores.csv](scores.csv).
