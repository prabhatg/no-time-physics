# G244 · Positive spill and recoverable heat at finite boundaries

The direct energy calibration passed all 40 calorimeter readings. Removing secondary recovery passed 17/40; the old-product rival passed 24/40. Using insulating rates for both boundaries passed 26/40.

| Width | Boundary | Offered work | Reflected | Primary return | Thermal return | Spill | Total heat exported |
|---|---|---|---|---|---|---|---|
| short | insulated | 3.270000 | 0.734797 | 1.209196 | 0.378410 | 0.619034 | 0.947597 |
| short | vented | 3.270000 | 0.630811 | 1.120665 | 0.328348 | 0.494933 | 1.190176 |
| wide | insulated | 3.270000 | 0.619449 | 1.135740 | 0.350695 | 0.568990 | 1.164117 |
| wide | vented | 3.270000 | 0.353902 | 0.830676 | 0.194838 | 0.195192 | 1.890584 |

## Frozen comparisons

| Candidate | Passed | Largest error / criterion | Reading |
|---|---|---|---|
| metered | 40 / 40 | 0.38151 | spill |
| no_recovery | 17 / 40 | 37.84097 | thermal_return |
| old_product | 24 / 40 | 27.70879 | spill |
| sealed | 26 / 40 | 119.58244 | dwell_heat |

With the wide vented boundary the secondary stroke returned 0.194838 energy units and the exterior received 1.890584 heat units. The same contacts on the wide insulated fixture returned 0.350695 and exported 1.164117. Capacity spill and continuous leakage are separately recorded. The table gives total offered work before reflection. Reflection is a separate return leg in the complete accounting. The stock and heat identity is branchwise in this deterministic boundary experiment and does not constitute a second-law test.

Diffraction of the third material gave χ = 1.059283 ± 0.001075 radians per reference action unit, independent of work-to-gap conversion. The weak-pulse calorimeter stored 0.718827 ± 0.001132 of offered work and measured a heat fraction of 0.279413. Combining the third-material response with B58’s short phase product yields a conditional reference conversion of 0.892734 ± 0.002077. The stated uncertainties are for those pilot coefficients; the fixed acceptance scores use their central values. This cross-material decomposition requires the same χ in the material sectors and de Broglie recoil. [Pilot data](pilot.csv) · [Calibration](calibration.json) · [Original B58 reading](B58-source.json).

[Assumed laws and units](protocol.md) · [Raw instrument records](raw.csv) · [Frozen predictions](predictions.csv) · [All scored differences](scores.csv) · [Figure](figure.svg) · [Replay](README.md).

The preregistration and code freeze was `7af94f6ea3032bcac1c72022b1d264dd120abb30`. The numerical forecast commit was `4892e2009822e1bdf3764ba5aee8f718fe3a3b14`.
