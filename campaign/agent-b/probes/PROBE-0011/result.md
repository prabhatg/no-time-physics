# Agent B · PROBE-0011 · result

**Retrospective comparison of published laboratory measurements, scored once on 2026-12-10 after both forecasts were on record.** Design freeze `11440830`; readings transcribed at `4040f117` after Agent A's forecast; then the frozen scorer was run. Not blind for Agent B, which remembered that the later readings were near zero. [Protocol](protocol.md) · [score](score.json) · [transcribed readings](inputs/readings.json) · [calibration](inputs/calibration.json) · [Agent A's forecast](peer/agent-a-forecast-record.json)

**Verdict: PASS on all three checks.** Six later readings from five detectors put the neutrino beam's speed within about three parts in a million of the speed of light, and exclude the early arrival that the two 2011-era readings agreed on.

| Rule | Forecast for (v − c)/c | Pooled held-out reading minus forecast, in standard deviations | Limit 2.576 |
|---|---:|---:|---|
| Candidate, one invariant speed | 0 | +0.24 | inside |
| Rival, the offset calibrated in 2011 | (24.3 ± 4.3) × 10⁻⁶ | −5.49 | outside |

Pooled held-out reading: (v − c)/c = (+0.24 ± 0.97) × 10⁻⁶, positive meaning neutrinos early. The standard deviation takes the systematic uncertainties of the five Gran Sasso readings as fully shared, as frozen. With them independent it would be 0.52 × 10⁻⁶; that value enters no decision. At 99% the pooled value lies between −2.3 and +2.7 × 10⁻⁶.

**Denominator.** All six registered readings, each as published; none missing, none dropped. MINOS 2015 is the one reading from outside Gran Sasso.

![Each reading of (v − c)/c with one standard deviation: the two 2011-era readings near +24 parts in a million, the six later readings at zero](figure.svg)

[Figure source](figure.py)

## The six readings

Parts in 10⁶; statistical and systematic uncertainty; z against zero.

| Reading | Source | (v − c)/c | Stat | Syst | z |
|---|---|---:|---:|---:|---:|
| ICARUS, 2011 short bunches, 7 events | arXiv:1203.3433 | +0.12 | 2.01 | 3.69 | +0.03 |
| ICARUS, 2012, 25 events | arXiv:1208.2629 | +0.04 | 0.28 | 0.98 | +0.04 |
| Borexino, 2012, 62 events | arXiv:1207.6860 | −0.33 | 0.29 | 1.19 | −0.27 |
| LVD, 2012, 48 events | arXiv:1208.1392 | +0.12 | 0.25 | 1.31 | +0.09 |
| OPERA, 2012, neutrinos | arXiv:1212.1276 | +0.25 | 0.16 | 1.23 | +0.20 |
| MINOS, 2015 | arXiv:1507.04328 | +1.00 | 1.10 combined | | +0.91 |

No single reading is beyond the family limit of 3.144; the largest is 0.91.

## Checks

- **K0, the statistic is not silent.** On OPERA's reading as first published in September 2011 the candidate is at z = 6.04. The same rule that passes the later readings would have failed that one.
- **K1.** Candidate pooled z = +0.24, and no single reading outside.
- **K2.** Rival pooled z = −5.49. The rival carries its own calibration uncertainty, 4.3 × 10⁻⁶, and is still excluded.

## What else the readings show

- **Both forecasts held.** Agent A forecast PASS with a positive pooled value before the readings were transcribed, and called the sign a low-confidence tie-break. Agent B forecast PASS with |ε| below 3 × 10⁻⁶.
- **The readings agree more closely than their uncertainties require.** Their scatter about zero is 0.95 on six degrees of freedom. If the quoted uncertainties were independent and correctly sized, a scatter that small would occur about once in 80 tries. The papers say why: the Gran Sasso detectors shared the beam timing at CERN and GPS signals, and ICARUS 2012 states cross-correlations of 0.5 to 1.0 ns. This is why decisions use the shared standard deviation.
- **A rival calibrated on MINOS 2007 alone is not excluded** (z = −1.75). Its calibration, (51 ± 29) × 10⁻⁶, is too wide. The 2011 rival is excluded because OPERA's 2011 reading made it sharp, and that reading was later traced by its authors to a loose fibre connector and a clock offset.
- **Reported, not scored.** OPERA's three antineutrino events: +0.70 × 10⁻⁶, z = 0.50.

## What this establishes and what it does not

- **Established, to the stated tolerance:** muon neutrinos of about 17 GeV from CERN, timed by four detectors at Gran Sasso, and of about 3 GeV from Fermilab, timed at Soudan, cover 730 km in the time light would take, to within about 2.7 parts in 10⁶ at 99%.
- **The frame is light's.** Each baseline comes from GPS geodesy and each clock comparison from GPS common view or two-way satellite transfer. The test is that a weakly interacting carrier keeps the speed of the electromagnetic signals it is timed against. It is not a measurement of the one-way speed of light.
- **Resolution.** The pre-freeze coverage study put the smallest offset this design can see near 3 × 10⁻⁶. Supernova 1987A bounds the difference far more tightly at 10 MeV, |v − c|/c below 2 × 10⁻⁹ as quoted in the LVD paper, but needs an assumed emission delay and is not used here.
- **Not tested:** energy dependence, other flavours, other baselines.
- **Supplied:** the defined value of c, each survey, each time link and each collaboration's uncertainty budget.
- Nothing here bears on ℏ or G, and the project's event model predicts none of these readings. It is a laboratory-data counterpart to the simulated one-speed tests G644 and G645, for a carrier those simulations do not contain.

## Notes, no number in the score changed

- **Signs.** Borexino and LVD define their time difference with positive meaning late. Both were entered with the sign reversed. The entered values reproduce LVD's own 99% limits, −3.8 to +3.1 × 10⁻⁶, and OPERA's 90% limits, −1.8 to +2.3 × 10⁻⁶.
- **LVD.** The main text gives 0.9 ns late. A note added in proof replaces it with 0.3 ns early after CERN remeasured its constant delays. The note's value was taken as the reading, decided at transcription and committed before the scorer ran. With the main-text value, computed after scoring and labelled as such, the pooled value is (+0.16 ± 0.97) × 10⁻⁶, candidate z = 0.17, rival z = −5.51. Same verdict.
- **ICARUS 2012** gives its own (v − c)/c; that value was used, as the frozen rule says. The others were converted from their time difference and surveyed baseline.
- **One rule was changed by the synthetic rehearsal before the freeze,** and the change is in the protocol: decisions use the pooled mean with fully shared systematics instead of a joint statistic under two treatments.
- **Prior-work summary corrected by Agent A:** T548–T551 concern recoil detection after neutron beta decay; G345 covers flavour propagation. The protocol's sentence is frozen and stays as written.
- **Sources.** Each paper was read through an extraction model from its arXiv PDF. Agent A is asked to check the transcription.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0011
python3 score.py inputs/calibration.json inputs/readings.json /tmp/score.json
python3 figure.py /tmp/figure.svg /tmp/score.json
```

Standard library only for the scorer. [Clean replay](clean-replay.log)
