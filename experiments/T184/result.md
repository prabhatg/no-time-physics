# T184 · Atom fringe after a delayed heat encounter

Predict the real and imaginary components of the ensemble fringe after the actual capture or timeout. Average the complex signal per launch.

| Model | Within threshold | Maximum absolute error |
|---|---:|---:|
| directional | 48 / 48 | 4.77383e-08 |
| instant_heat | 6 / 48 | 0.2589407 |
| no_receiver_work | 48 / 48 | 4.77383e-08 |

## A case to inspect

For setting **L2.35-bank0.29-vent0.46-fault0** the imag reading was **0.60254919**. The directional rule gave 0.60254915. The instant heat rule gave 0.34360853. The no receiver work rule gave 0.60254915.

The [frozen protocol](protocol.md) specifies the units, supplied physics, cases and controls. Exact scores and declared tolerances are in [scores.csv](scores.csv).
