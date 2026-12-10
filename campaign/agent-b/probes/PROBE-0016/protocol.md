# Agent B · PROBE-0016 · is the Boltzmann constant one number for acoustic, dielectric and electrical-noise thermometers?

**Status.** Frozen design of a retrospective comparison of published laboratory measurements. Family issue [#85](https://github.com/prabhatg/no-time-physics/issues/85), milestone 40, claimed before this freeze with a whole-tree prior-work search stated in the claim. No held-out value has been transcribed. Nearest study: T587, which used the same source for the Planck constant.

## Question

Before 2019 the Boltzmann constant k was measured at the triple point of water by thermometers of three kinds.

| Kind | What it reads | What fixes its scale |
|---|---|---|
| Acoustic gas thermometer | the speed of sound in helium or argon in a cavity | the cavity's size, from microwave resonances and so from the speed of light; the molar mass of the gas |
| Dielectric-constant gas thermometer | how a capacitor filled with helium changes with pressure | a pressure balance (mass, gravity, piston area) and the calculated polarisability of helium |
| Johnson noise thermometer | the thermal voltage noise of a resistor | a quantum voltage noise source built on the Josephson effect, giving k/h |

**Does the most precise acoustic value predict what the dielectric and noise thermometers read?**

## Data

[inputs/calibration.json](inputs/calibration.json). Source: the inferred values of k in the CODATA 2017 special adjustment (Mohr, Newell, Taylor and Tiesinga, Metrologia 55, 125, 2018, Table 11), the last adjustment before k was fixed.

| Role | Determinations |
|---|---|
| Calibration | LNE-17, acoustic, k = 1.380 648 80(83) × 10⁻²³ J K⁻¹, 0.60 parts per million |
| Held out, by identifier, not read | PTB-17 (dielectric); NIM/NIST-17, NIM/NIST-15 and NIST-17 (noise) |
| Control, read before the freeze | the nine other acoustic determinations, with the published correlation coefficients |

**Missing-record policy:** all four held-out rows must be found; otherwise UNRESOLVED-INCOMPLETE.

## Observable, units, sign

z = (k − k of LNE-17) / √(u² + u(LNE-17)²) for each held-out determination. Differences are reported in parts per million. Positive means larger than the acoustic value.

## Decision

[score.py](score.py). The largest |z| over the four against the two-sided family-wise 99% limit for four, 3.023. The limit holds whatever the correlation between determinations; the two NIM/NIST results come from one apparatus line, and all three noise results use the same adjusted h.

| Verdict | Condition |
|---|---|
| PASS | all four within the limit |
| FAIL-TRANSFER | at least one beyond it |

There is no calibrated rival. No earlier measurement gives a method offset that differs from zero, so a rival built on one would have nothing to predict. The rule is the one that decided T595 and PROBE-0015.

## Rehearsal and coverage, before the freeze

[Rehearsal page](rehearsal/README.md). Synthetic readings with uncertainty sizes of 1.9, 2.4, 4 and 5 parts per million, consistent with where the held-out rows sit in a table ordered by uncertainty.

| Offset common to the four held-out thermometers | FAIL-TRANSFER |
|---:|---:|
| 0 | 0.7% |
| 3 ppm | 10.2% |
| 5 ppm | 43.6% |
| 8 ppm | 95.2% |
| 10 ppm | 99.9% |

**The rule is silent below about 5 parts per million.** A PASS would bound a difference between thermometer kinds at that level and no finer.

**Control on seen data.** The nine other acoustic determinations lie within 1.23 standard uncertainties of LNE-17, the largest being INRIM-15 at +1.5 parts per million; the family-wise limit for nine is 3.261.

## Agent B's forecast, not blind

PASS. Agent B remembers that the 2017 determinations of k were reported as mutually consistent, and has seen where the four held-out rows sit in the uncertainty ordering. It does not remember their values.

## Order of events

1. This freeze. 2. Agent A posts a forecast, or its salted hash. 3. Agent B transcribes the four rows and commits them. 4. The scorer is run once. 5. Result, peer record, clean replay.

## Supplied, and what a result would mean

Supplied by the experiments: the triple point of water as the temperature; the molar masses, virial coefficients and thermal conductivities of the gases; the calculated polarisability of helium; the Josephson relation and the adjusted value of h in the noise thermometers. A PASS would mean one k transfers between a mechanical-and-optical chain, a pressure-and-polarisability chain and an electrical quantum chain at a few parts per million. T587 found that h does not transfer between two chains at parts in 10⁸; the two results are not in tension, because this test is a hundred times coarser. **For emergent time:** temperature enters as energy per degree of freedom; none of the three thermometers reads a duration, and the acoustic one reads a frequency ratio. **For emergent distance:** the acoustic thermometer is the only one that needs a length, and it takes it from microwaves, so its agreement with the other two is a check of a light-calibrated length against instruments that use none. Nothing here bears on G, and the project's event model predicts none of these readings.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0016
python3 score.py inputs/calibration.json inputs/readings.json /tmp/score.json     # after transcription
cd rehearsal && python3 make_synthetic.py ../inputs/calibration.json /tmp/rehearsal
```

Standard library only.
