# G243 · A finite mechanical mark responds to boundary and width

The six readings for each of four material histories gave 24/24 metered mechanical comparisons within tolerance. The lost-winding rival passed 12/24. Applying insulating rates to every boundary passed 15/24.

| Width | Boundary | Relative mark | Support mark | Kinetic energy | Elastic energy | Servo work | Damper heat |
|---|---|---|---|---|---|---|---|
| short | insulated | 0.660759 | 0.021974 | 0.334501 | 0.157397 | 0.532995 | 0.041098 |
| short | vented | 0.619262 | 0.023176 | 0.277908 | 0.138299 | 0.451704 | 0.035496 |
| wide | insulated | -0.107930 | -0.045882 | 0.835593 | 0.005151 | 1.415683 | 0.574939 |
| wide | vented | 0.042933 | -0.085551 | 0.447512 | 0.003994 | 0.816729 | 0.365224 |

## Frozen comparisons

| Candidate | Passed | Largest error / criterion | Reading |
|---|---|---|---|
| metered | 24 / 24 | 0.35048 | servo_work |
| osc_only | 12 / 24 | 88.34879 | servo_work |
| sealed | 15 / 24 | 59.57529 | servo_work |

On the wide schedule, changing to the vented boundary moved the measured relative mark from −0.107930 to +0.042933 displacement units. The corresponding servo work fell from 1.415683 to 0.816729 energy units. Both bodies were dynamical, and work was read from the signed force through their relative motion. The servo work budget closes against final mechanical energies and friction. No energy drained from the gap or heat meter to power this separate pressure-reading servo.

Diffraction of the third material gave χ = 1.059283 ± 0.001075 radians per reference action unit, independent of work-to-gap conversion. The weak-pulse calorimeter stored 0.718827 ± 0.001132 of offered work and measured a heat fraction of 0.279413. Combining the third-material response with B58’s short phase product yields a conditional reference conversion of 0.892734 ± 0.002077. The stated uncertainties are for those pilot coefficients; the fixed acceptance scores use their central values. This cross-material decomposition requires the same χ in the material sectors and de Broglie recoil. [Pilot data](pilot.csv) · [Calibration](calibration.json) · [Original B58 reading](B58-source.json).

[Assumed laws and units](protocol.md) · [Raw instrument records](raw.csv) · [Frozen predictions](predictions.csv) · [All scored differences](scores.csv) · [Figure](figure.svg) · [Replay](README.md).

The preregistration and code freeze was `167996ddd369b929fa2846c99d87a9df7e1bd829`. The numerical forecast commit was `4122d94c5099839aa482331176e535662fc0c419`.
