# Agent B · PROBE-0015 · result

**Retrospective comparison of published laboratory measurements, scored once on 2026-12-10 after both forecasts were on record.** Design freeze `e14295b4`; readings transcribed at `73e69d7c` after Agent A's forecast; the frozen scorer then ran once (`f84c2bdd`). Not blind for Agent B, which remembered all seven values roughly. [Protocol](protocol.md) · [score](score.json) · [transcribed readings](inputs/readings.json) · [calibration](inputs/calibration.json) · [Agent A's forecast](peer/agent-a-forecast.json)

**Verdict: FAIL-TRANSFER.** The proton radius read with muons does not predict every later reading made with electrons at their stated uncertainties: one of seven lies beyond the family limit. The rival calibration, the value recommended in 2010 from electron data, fails the same rule on three of seven and far worse overall.

| Held-out determination | r_p, fm | z against muonic hydrogen, 0.84087(39) | z against CODATA 2010, 0.8775(51) |
|---|---|---:|---:|
| H 2S–4P, Garching 2017 | 0.8335(95) | −0.78 | **−4.08** |
| H 1S–3S, Paris 2018 | 0.877(13) | +2.78 | −0.04 |
| H 2S–2P Lamb shift, York 2019 | 0.833(10) | −0.79 | **−3.96** |
| H 1S–3S, Garching 2020 | 0.8482(38) | +1.92 | **−4.61** |
| H 2S–8D, Colorado 2022 | 0.8584(51) | **+3.43** | −2.65 |
| e–p scattering, PRad 2019 | 0.831(14) | −0.71 | −3.14 |
| e–p scattering through initial-state radiation, Mainz 2021 | 0.878(33) | +1.13 | +0.01 |
| Largest of seven, limit 3.189 | | 3.43, outside | 4.61, outside |
| χ² about the calibration, 7 values | | 26.1 | 70.5 |

Sign: reading minus calibration. Each z combines the reading's and the calibration's standard uncertainty.

**Denominator.** All seven registered determinations, each as its own abstract states it. None missing, none dropped. For Mainz the 2021 reanalysis is the reading, as the rule requires; the 2017 analysis of the same data gave about 0.81 fm with a total uncertainty near 0.08.

![Seven electron-based proton radii against the muonic value at 0.841 and the 2010 band at 0.8775; four lie on the muonic line, two on the 2010 band, one between](figure.svg)

[Figure source](figure.py)

## Outside the decision

| Pool | Mean, fm | Scatter χ² | Mean, scatter scaled in | Against muonic | Against 2010 |
|---|---|---|---|---:|---:|
| all seven | 0.8495 ± 0.0027 | 15.7 on 6 | ± 0.0043 | +2.0 | −4.2 |
| five hydrogen lines | 0.8500 ± 0.0027 | 13.2 on 4 | ± 0.0049 | +1.8 | −3.9 |
| two scattering | 0.838 ± 0.013 | 1.7 on 1 | ± 0.017 | −0.2 | −2.2 |

- **The electron readings do not agree with each other.** Their scatter about their own mean is 15.7 on 6 degrees of freedom, which chance gives about once in 65. The z columns above use uncertainties widened by that scatter.
- **No split by method.** Spectroscopy minus scattering: +0.012 fm, 0.9 standard deviations.
- **Forecasts.** Agent A: FAIL-TRANSFER, two of seven beyond 2.576 and one beyond 3.189. All three right, to the count. It expected the pooled electron mean 0.005 fm above the muonic value; it is 0.0087 fm above. Agent B forecast FAIL-TRANSFER for both calibrations; not blind.

## What the failure is

Two hydrogen lines, 1S–3S in Paris and 2S–8D in Colorado, read 2.8 and 3.4 standard deviations above the muonic value. Two other hydrogen lines and the Lamb shift read slightly below it. The same 1S–3S interval measured in Garching reads 2.1 of its own and Paris's combined uncertainties below Paris. So the failure of the muonic calibration is carried by measurements that also disagree with their neighbours. It is at least as much a statement about the electron measurements' uncertainty budgets as about whether a muon and an electron see one proton.

## What this means for emergent distance

The proton radius is a length read from frequencies: each hydrogen line shifts by an amount proportional to r_p², and a pair of lines gives r_p together with the Rydberg constant. Scattering reads the same length from the slope of a cross-section at low momentum transfer. The muon reads it from a 2 meV level splitting, with a bound-state orbit 200 times smaller.

- **Established, to the stated tolerance:** three unlike instruments give one length at the 1% level, 0.84 to 0.85 fm, and the 2010 value near 0.88 fm is excluded by the later electron data themselves (pooled z −4.2 with scatter scaled in).
- **Not established:** agreement at the instruments' own stated precision. The best hydrogen values differ from the muonic one by 0.007 to 0.018 fm against quoted uncertainties of 0.004 to 0.005 fm.
- **Supplied:** bound-state QED for hydrogen and muonic hydrogen, including the proton-structure corrections in the muonic case; the 1S–2S frequency, common to four of the five hydrogen values; radiative corrections and a form-factor model in scattering. The project's event model supplies none of these and predicts none of the readings.

## What this means for emergent time

Indirectly. Every hydrogen value is a pair of optical frequencies measured against caesium clocks, and all but the Lamb shift use the same 1S–2S frequency. The disagreement between lines is therefore not a clock problem: the frequency references agree far better than the lines do. It sits in line shapes and systematic shifts.

## What this establishes and what it does not

- **Resolution.** Pre-freeze coverage: the rule fails 0.9% of the time when every source reads the candidate; it cannot tell one discrepant instrument (fails 79%) from uncertainties understated across the board (fails 56% at a factor of two). The per-source table and the scatter are what distinguish them, and here they point to the second as much as the first.
- **Lepton universality.** A muon–electron difference in the proton's apparent size is not required by these data: with the scatter scaled in, the pooled electron value is 2.0 standard deviations above the muonic one.
- Nothing here identifies ℏ, c or G. The Rydberg constant, which carries ℏ and c, moves with r_p in every hydrogen value; this study reads only r_p.

## Notes

- [Clean replay](clean-replay.log).
