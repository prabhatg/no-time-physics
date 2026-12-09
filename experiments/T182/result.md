# T182 · Two reunion clocks and capture yield

Predict the population means of two unwrapped running phases and the capture fraction before launch. Population includes timeouts.

| Model | Within threshold | Maximum absolute error |
|---|---:|---:|
| directional | 72 / 72 | 3.343151e-08 |
| instant_heat | 30 / 72 | 0.1357954 |
| no_receiver_work | 72 / 72 | 3.343151e-08 |

## A case to inspect

For setting **L2.35-bank0.29-vent0.46-fault0** the rotor reading was **3.1399091**. The directional rule gave 3.1399091. The instant heat rule gave 3.2757044. The no receiver work rule gave 3.1399091.

The [frozen protocol](protocol.md) specifies the units, supplied physics, cases and controls. Exact scores and declared tolerances are in [scores.csv](scores.csv).
