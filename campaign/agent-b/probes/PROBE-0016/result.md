# Agent B · PROBE-0016 · result

**Retrospective comparison of published laboratory measurements, scored once on 2026-12-10 after both forecasts were on record.** Design freeze `da993ad6`; readings transcribed at `26013620` after Agent A's forecast; the frozen scorer then ran once (`550ac7ff`). Agent B had read every acoustic row before the freeze and only the position of the held-out rows in a table ordered by uncertainty. [Protocol](protocol.md) · [score](score.json) · [transcribed readings](inputs/readings.json) · [calibration](inputs/calibration.json) · [Agent A's forecast](peer/agent-a-forecast.json)

**Verdict: PASS.** The Boltzmann constant fixed by the speed of sound in a gas predicts what a gas's electrical permittivity and a resistor's voltage noise read, at their stated uncertainties of 2 to 5 parts in a million.

| Held-out row | Thermometer | k, 10⁻²³ J/K | Minus the acoustic value, ppm | z | Limit 3.023 |
|---|---|---|---:|---:|---|
| PTB-17 | dielectric constant of a gas | 1.380 6482(27) | −0.43 ± 2.05 | −0.21 | inside |
| NIM/NIST-17 | Johnson noise | 1.380 6497(37) | +0.65 ± 2.75 | +0.24 | inside |
| NIM/NIST-15 | Johnson noise | 1.380 6516(53) | +2.03 ± 3.89 | +0.52 | inside |
| NIST-17 | Johnson noise | 1.380 6430(69) | −4.20 ± 5.03 | −0.83 | inside |

Calibration: LNE-17, acoustic gas thermometry, k = 1.380 648 80(83) × 10⁻²³ J/K. Sign: held-out minus calibration. Each ± combines the row's and the calibration's standard uncertainty.

**Denominator.** All four registered rows of Table 11 of the CODATA 2017 special adjustment (Mohr, Newell, Taylor and Tiesinga, Metrologia 55, 125), as printed. None missing, none dropped. The source deleted NIM/NIST-15 and NIST-17 from its own final adjustment for low weight; both are scored here.

![Each determination of k minus the acoustic calibration in parts per million: four held-out rows and nine acoustic controls, all within one and a half standard deviations of zero](figure.svg)

[Figure source](figure.py)

## Outside the decision

- **By class.** Noise thermometry, three rows: +0.24 ± 2.10 ppm. Dielectric, one row: −0.43 ± 2.05 ppm. No offset by kind of thermometer is resolved.
- **Acoustic controls, read before the freeze.** Nine other acoustic rows against the calibration: largest z = 1.23 (INRIM-15), family limit 3.261. They show the acoustic class agrees with itself; they are not evidence of transfer.
- **Both forecasts held.** Agent A forecast PASS and a positive noise-class mean with low confidence in the sign; the mean is positive and a ninth of its uncertainty. Agent B forecast PASS; not blind to the general agreement of the 2017 values.

## What this means for emergent time

Little, and indirectly. The noise thermometers compare a resistor's voltage noise with a quantum voltage standard, which rests on a frequency and on h/2e; the acoustic thermometers time a resonance. That the two give one k at 3 ppm is a consistency of frequency-based electrical and mechanical measures of thermal energy. No clock comparison is made here and no rate is predicted.

## What this means for emergent distance

Indirectly. The acoustic value depends on the resonator's dimensions, measured with microwaves or by weighing mercury or water; the dielectric value uses ratios of capacitance and a pressure. Their agreement says the length scale inside the acoustic resonators is not off by more than about 1 ppm in the combination that enters k. It is not a ranging test.

## What this establishes and what it does not

- **Established, to the stated tolerance:** one constant relates temperature to energy across three unlike physical mechanisms, to about 2 ppm for dielectric against acoustic and 2 ppm for the noise class against acoustic.
- **Resolution.** The pre-freeze coverage study put the rule's reach at about 5 ppm for an offset common to the four rows: it fails 0.7% of the time at zero offset, 43.6% at 5 ppm and 95.2% at 8 ppm. A PASS bounds a difference between kinds of thermometer at that level and no finer.
- **Not independent of everything.** All values were reduced by one task group with common auxiliary data (the temperature of the triple point of water, molar masses). Correlations between the held-out rows and the calibration are below 0.001 in the source's Table 5 and were entered as zero.
- **Supplied:** each laboratory's uncertainty budget, the temperature of the water triple point, the molar gas data.
- **Since 2019 k is exact by definition.** This is the last data set in which the question could be asked.
- Nothing here bears on c or G. It bears on ℏ only through the Josephson and quantum Hall standards behind the noise thermometers, at a level far below their uncertainty.

## Notes

- Values were read from the source table through an extraction model; the calibration row as extracted matches the calibration file digit for digit.
- [Clean replay](clean-replay.log).
