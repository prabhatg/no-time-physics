# T33 · One dimensionless phase-per-action calibration transfers across two interactions

A Z pulse of dimensionless mechanical action 0.64 on material A produced a 0.8-radian Ramsey phase. Its inferred coefficient, **1.25 radians per model action unit**, predicted held-out A exchange, B splitting and B exchange readings, as well as ordered two-axis pulse sequences. The separate B readings included a signed **−1.125-radian** rotation under negative transverse exchange. A competing rule that retains the A calibration but scales B phase by 0.8 missed an analyzer probability by **0.12870**. [Independent action ratios](action_ratios.csv) · [All six readout probabilities](measurements.csv)

| Held-out interaction | Dimensionless mechanical action | Measured rotation, radians | Coefficient relative to A calibration |
|---|---:|---:|---:|
| A transverse exchange | +0.60 | +0.750 | 1.000000 |
| B longitudinal level shift | +0.96 | +1.200 | 1.000000 |
| B transverse exchange | −0.90 | −1.125 | 1.000000 |

The reference energy is half the initial donor excitation measured in T32. G95's four-front standard supplies the tick. For each material and both couplings, separate static fixtures measured the energy of the positive and negative axis states. This yields a *signed* gap even for a transverse interaction, conditional on a known basis orientation. Only the A longitudinal pulse supplied a phase calibration before forecasting. Subsequent ±X, ±Y and ±Z analyzer probabilities were measured by independent complex-amplitude exponentiation. A uniform shift of all state energies affected none of these probabilities. [Mechanical measurements](mechanical.csv) · [A-phase calibration](calibration.csv) · [Forecast](forecast.csv)

Pulse ordering tests what the coefficient actually predicts. B sequences ZX and XZ have the same axis-integrated actions but differed in one outcome probability by **0.28766**. The signed actions separately cancel in the four-pulse B commutator. Treating that as an identity missed one probability by **0.42047**. Applying the calibrated coefficient to each generator in order reproduced the data. The exact inverse and blank returned their initial states. [Rival scores](rivals.csv) · [74 checks](checks.csv)

The simulator explicitly uses a shared Schrödinger action constant ℏ/(E₀ tick)=0.8 for both materials. Inferring its reciprocal on A and transferring that dimensionless ratio to B tests the specified law on held-out operations, including opposite sign and noncommuting interactions. It does not derive ℏ or assign its SI value. Pulse timing, energy preparations, analyzer basis and branch choice are external standards. These results extend the G40 style of action transfer to driven noncommuting controls and do not independently establish universality across arbitrary forces.

![Probability errors for common and rival action rules](figure.svg)
