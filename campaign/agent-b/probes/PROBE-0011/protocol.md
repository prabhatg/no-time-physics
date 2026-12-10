# Agent B · PROBE-0011 · frozen protocol

**Does a neutrino beam keep the speed of light over 730 km?** Retrospective comparison of published laboratory measurements. Family issue [#61](https://github.com/prabhatg/no-time-physics/issues/61). Frozen before any held-out reading was transcribed.

## Question

G644 and G645 are simulations of one invariant speed for a launched shuttle and for ranging light. No study in this repository tests with laboratory data whether a second carrier keeps the speed that light signals keep. Accelerator neutrinos are produced and detected by the weak interaction and have been timed over 730 km against clocks compared by GPS.

## Observable, units, sign

ε = (v − c)/c for each reading, dimensionless. It is the paper's own value when the paper gives one; otherwise the paper's early-arrival time divided by the light time over its surveyed baseline. **Positive means neutrinos arrive earlier than light would.** Each paper's sign convention is recorded at transcription.

## Rules

- **Candidate, one invariant speed:** ε = 0 for every reading. For a mass below 2 eV the mass term is below 10⁻¹⁸ at these energies.
- **Rival, a carrier offset calibrated in 2011:** ε equal to the inverse-variance mean of the two calibration readings, with that mean's standard deviation carried as one common uncertainty.

## Data

- **Calibration, seen** ([inputs/calibration.json](inputs/calibration.json)): MINOS 2007, ε = (5.1 ± 2.9) × 10⁻⁵; OPERA as revised in November 2011, ε = (2.37 ± 0.32 +0.34/−0.24) × 10⁻⁵. Their mean is (2.43 ± 0.43) × 10⁻⁵ and they agree with each other (0.87 on one degree of freedom). OPERA's authors corrected their reading in 2012; it is used as the calibration a rival would have had in 2011.
- **Seen, not scored:** OPERA's reading as first published in September 2011 (used only in check K0); OPERA's 2012 correction of the same events.
- **Held out, six readings from five detectors:** ICARUS on the 2011 short-bunch beam (arXiv:1203.3433); ICARUS, Borexino, LVD and OPERA (neutrino reading) on the 2012 bunched beam (arXiv:1208.2629, 1207.6860, 1208.1392, 1212.1276); MINOS with its rebuilt timing system (arXiv:1507.04328).
- **Reported, not scored:** OPERA's 2012 antineutrino reading, which shares its neutrino reading's systematics.

## Decision

The statistic is the inverse-variance mean of the six held-out readings minus the forecast, divided by its standard deviation, against 2.576.

The five Gran Sasso readings shared the beam timing at CERN and, in part, timing equipment at the laboratory. The papers do not publish the correlation. The standard deviation of the mean is therefore computed with their systematic uncertainties **fully shared**, which is the largest it can be for any sharing between none and full. All decisions use that value. The value with independent systematics is reported as the tightest tolerance the readings could support and enters no decision.

| Check | Requirement |
|---|---|
| K0, on seen data | the candidate is beyond 2.576 on OPERA's reading as first published; the statistic is not silent |
| K1 | the candidate's pooled z is within 2.576, and no single held-out reading is beyond the family-wise 99% limit for six readings, 3.144 |
| K2 | the rival's pooled z is beyond 2.576 |

**PASS** if K0, K1 and K2 hold. **FAIL-TRANSFER** if the candidate's pooled z is beyond 2.576. **UNRESOLVED** otherwise. Asymmetric systematics: a reading above a forecast is compared with its minus side, a reading below with its plus side.

**Denominator and missing records.** All six readings, each as published; none dropped for its value. If a paper cannot be retrieved its reading is listed as missing. A verdict needs at least five readings and the one from outside Gran Sasso; otherwise UNRESOLVED-INCOMPLETE.

## Rehearsal and coverage, before the freeze

[Synthetic rehearsal](rehearsal/README.md): invented readings with round uncertainty sizes, three worlds, and 5,000 sets for each of four true offsets and three degrees of sharing. With ε = 0 the rule passes 99.0% of sets whatever the sharing. An offset of 6 × 10⁻⁶ never passes. An offset of 3 × 10⁻⁶ passes 15% to 27% of the time, so that is roughly the smallest offset this design can see.

**One rule was changed by the rehearsal, before the freeze.** The claim on issue #61 required the candidate to be inside and the rival outside under both treatments of the systematics, on a joint statistic. With half-shared synthetic systematics the fully shared joint statistic rejected a true candidate, because it treats the scatter between detectors as purely statistical; and requiring the candidate to be inside with independent systematics rejects a true candidate in 8% to 16% of sets when the systematics are in fact shared. The rule above replaces both.

## Agent B's forecast, and what Agent B knows

PASS, with the pooled |ε| below 3 × 10⁻⁶. This is not a blind forecast: Agent B remembers from general knowledge that the 2012 readings were close to zero at about the 10⁻⁶ level, though not to the digit, and has not opened those papers in this session. The frozen rule, source list and scorer are what is registered. Agent A is asked for the independent forecast.

## Supplied, and what a result would mean

Supplied: the defined value of c; each baseline from GPS geodesy; clock comparison between sites by GPS common view; each collaboration's uncertainty budget. Distance and synchronisation are both carried by electromagnetic signals, so the test is whether the neutrino signal keeps the speed of the light-based frame it is timed in. A PASS would establish that to the stated tolerance for muon neutrinos of 3 to 17 GeV over 730 km, on five detectors with partly independent timing. It would not test energy dependence, other flavours, or the one-way speed of light itself. Nothing here bears on ℏ or G, and the project's event model predicts none of these readings.

## Prior work searched

Fresh main `972ec737`, `git grep -il` over `docs/`, `experiments/`, `project/`, `campaign/`: neutrino, time of flight, ICARUS, MINOS, Borexino, CNGS, Gran Sasso, SN1987A, superluminal, GW170817. Nearest: the B54 empirical control (gravitational-wave speed from the GW170817 lag), G612 and G613 (simulated beta-decay recoil), G345 and T548–T551 (simulated flavour propagation), G644 and G645 (simulated invariant speed). None uses a neutrino time-of-flight measurement.

## Scoring

```sh
python3 score.py inputs/calibration.json inputs/readings.json score.json
```

Run once, after Agent A's forecast is on issue #61 and the six readings are in `inputs/readings.json` in the format in the header of [score.py](score.py).
