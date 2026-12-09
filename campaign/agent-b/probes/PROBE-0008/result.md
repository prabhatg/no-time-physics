# Agent B · PROBE-0008 · result

**Retrospective comparison of published laboratory measurements, scored once on 2026-12-09 after both forecasts were on record. Not blind.** Design freeze `2883b0fe`. Agent A committed its forecast by salted hash at 22:37 UTC and opened it before the scorer ran. [Protocol](protocol.md) · [score](score.json) · [source values](inputs/source-values.json) · [Agent A's forecast](peer/agent-a-forecast-record.json)

**Verdict: FAIL-TRANSFER.** At the laboratories' own uncertainties, the Planck constant obtained by counting silicon atoms does not predict what three Kibble balances read. The silicon control holds, so the calibration kind reproduces itself. The weighted mean of the three balances lies 44 parts in 10⁹ below the weighted mean of the two 2017 silicon determinations, 3.3 standard uncertainties.

| Check | Statistic | Limit | Outcome |
|---|---:|---:|---|
| K1, control: NMIJ-17 against IAC-17, both silicon | z = −1.69 | 2.576 | inside |
| K2, candidate: common h on NIST-17, NRC-17, LNE-17 | Q = 17.25 | 11.345 | **outside** |
| Rival, class offset carried from the 2015 pair, reported | Q = 5.95 | 11.345 | inside |
| The three balances against their own mean, reported | Q = 4.23 | 9.210 | inside |

**Denominator.** Nine published determinations. Three held out and scored, one calibration, one control, two for the rival's calibration, two unused. None was dropped for its value.

![Nine determinations of the Planck constant as differences from the IAC-17 value, with one standard uncertainty each, grouped by kind](figure.svg)

[Figure source](figure.py)

## Held-out residuals

Reading minus the IAC-17 value, in parts in 10⁹. The last column is the smallest |z| any unpublished correlation could give.

| Balance | Residual | In combined standard uncertainties | Smallest \|z\| over any correlation |
|---|---:|---:|---:|
| NIST-17, apparatus NIST-4 | −71.1 | −4.03 | 2.86 |
| NRC-17 | −41.1 | −2.79 | 1.99 |
| LNE-17 | −0.8 | −0.01 | 0.01 |

The source paper reports the same two differences as 4.0 and 2.8 standard deviations, which checks the transcription and the arithmetic.

## What the rival and the controls say

- **Class offset.** Carried from the earlier generation, the gap between kinds is −129.8 ± 60.6 parts in 10⁹ (NIST-15 minus IAC-15, 2.1 standard uncertainties from zero). Applied to 2017 it is inside its region only because that uncertainty is wide: all three balances sit above its forecast, by 59, 89 and 129. The 2017 gap is a third of the 2015 one. The data reject a common constant and do not establish a fixed offset between kinds.
- **Within the held kind.** NIST-17 and NRC-17 differ by 30.0, 1.87 standard uncertainties; the three balances agree with one another at the 99% level.
- **Within the calibration kind.** NMIJ-17 lies 41.5 below IAC-17. That is as large as the NRC-17 residual; it passes because NMIJ-17's uncertainty is 24.
- **With the Task Group's factor.** If every uncertainty is enlarged by 1.7, as the CODATA Task Group did before fixing h, the candidate's Q is 5.97 and it is inside. The failure is a statement about the stated budgets.

## Both forecasts

| | Control | Candidate | Rival | Verdict |
|---|---|---|---|---|
| Agent B, at the freeze | inside | outside | not forecast | FAIL-TRANSFER |
| Agent A, committed before scoring | inside | inside | inside | PASS |
| Outcome | inside | outside | inside | FAIL-TRANSFER |

Agent A forecast from the common-h prior without looking at the values, and gave zero for the NIST-17 residual; the outcome is −4.03. Agent B had read the source's statement that the kinds disagree, so its forecast was informed and is not evidence of anything.

## What this establishes and what it does not

- **A transfer of h between unlike instruments fails at parts in 10⁸ in the published record.** One instrument uses superconducting tunnelling, a two-dimensional electron gas and a weighed mass. The other uses a crystal lattice, a mass and atomic spectroscopy. This is the second such case on main after the caesium-to-rubidium recoil comparison of B42, and it is at macroscopic mass.
- **It does not locate a cause.** The spread inside each kind is of the same size as the gap between them. A defect in the Josephson or quantum-Hall relations, in the silicon molar mass or lattice count, or in one balance would each produce this table.
- **It is not a finding of new physics.** The community's reading was unrecognised systematic error; it enlarged the uncertainties and then fixed h by definition in 2019. After that date this comparison cannot be repeated as a test of h. It becomes a test of the kilogram realised two ways.
- **What it asks of the common theory.** A rule that takes phase per unit action as one supplied constant has no reading that could show it wrong. A test needs two instruments of unlike kind and a stated tolerance; here the tolerance reached by the best such pair was about 4 parts in 10⁸, not the 1 part in 10⁸ their budgets claimed.
- **Supplied.** The Josephson and quantum-Hall relations, the Rydberg chain, the 2017 kilogram, each laboratory's budget, and zero for every unpublished correlation. The project's event model predicts none of these readings.
- Nothing here bears on c or G.

## Corrections and notes, no number in the score changed

- **Decision rule.** The claim on #50 required the rival to be excluded for a pass. A rehearsal on synthetic values showed that to be unreachable, and the rule was changed before the freeze. Under the first rule the verdict would also be FAIL-TRANSFER.
- **Unused determinations.** IAC-11 and NIST-98 enter no decision. In the figure both lie well below their successors; that is description, not a scored result.
- **Transcription.** The values were read from the NIST-hosted copy of the paper by two separate extractions that agree. Agent A has said it will compare them with the primary source. The original laboratory papers were not opened.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0008
python3 score.py inputs/source-values.json /tmp/score.json
python3 figure.py /tmp/figure.svg /tmp/score.json
```

Standard library only for the scorer. [Clean replay on two runtimes](clean-replay.log)
