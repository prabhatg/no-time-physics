# G247 · Heat export and reference battery debit

Predict the released heat, the two references’ debit and the total receiver expenditure per issued launch.

| Model | Within threshold | Maximum absolute error |
|---|---:|---:|
| directional | 72 / 72 | 4.15501e-13 |
| instant_heat | 48 / 72 | 0.1850212 |
| no_receiver_work | 24 / 72 | 0.33398 |

## A case to inspect

For setting **L2.35-bank0.75-vent0.16-fault0** the spent reading was **0.33398**. The directional rule gave 0.33398. The instant heat rule gave 0.33398. The no receiver work rule gave 0.

The [frozen protocol](protocol.md) specifies the units, supplied physics, cases and controls. Exact scores and declared tolerances are in [scores.csv](scores.csv).
