# Agent B · PROBE-0010 · result

**Retrospective comparison of published laboratory measurements, scored once on 2026-12-10 after both forecasts were on record.** Design freeze `940a7d2a`. Agent A committed its forecast by salted hash and opened it before Agent B read either held-out table. [Protocol](protocol.md) · [score](score.json) · [transcribed tables](inputs/comparisons.json) · [calibration](inputs/calibration.json) · [Agent A's forecast](peer/agent-a-forecast-record.json)

**Verdict: UNRESOLVED.** In both later key comparisons of kilogram realisations the Kibble balances assign more mass than the silicon spheres, as the 2017 gap predicts, and in neither is the difference far enough from zero or from the 2017 value to exclude one of them at the 99% level. The difference fell from 33 µg in 2021 to 13 µg in 2024.

| Comparison | Role | Kibble minus XRCD, mg at 1 kg | SD | z against the 2017 gap, +0.0444 | z against zero |
|---|---|---:|---:|---:|---:|
| CCM.M-K8.2019 | seen, not scored | +0.0290 | 0.0152 | −0.76 | 1.91 |
| CCM.M-K8.2021 | held out | +0.0331 | 0.0155 | −0.55 | 2.13 |
| CCM.M-K8.2024 | held out | +0.0126 | 0.0136 | −1.66 | 0.92 |

Both rules are inside 2.576 in both held-out comparisons.

**Denominator.** Every participant is in its kind. 2021: six Kibble balances, two XRCD, one joule balance. 2024: six Kibble balances, three XRCD, one joule balance. None was dropped for its value. Unpublished correlations between laboratories are taken as zero.

![Kibble balances minus XRCD in the three key comparisons, against the 2017 gap and against zero](figure.svg)

[Figure source](figure.py)

## What the tables show

- **The sign held.** The difference is positive in all three comparisons. Agent A and Agent B both forecast that, and both forecast UNRESOLVED.
- **By kind.** Kibble balances stood at +0.0121 mg from the reference value in 2021 and +0.0060 in 2024. The XRCD results stood at −0.0210 and −0.0066. Most of the narrowing came from the silicon side.
- **The two heaviest results.** The reports give NRC minus PTB as 0.050 mg in 2021, nearly three times its uncertainty, and 0.028 mg in 2024. These two carry most of the weight in each kind, so the comparison between kinds is largely a comparison between two instruments.
- **With a correlation of 0.5 between the XRCD results** the z against zero drops to 1.89 and 0.75.
- **Joule balance.** One instrument: +0.0172 in 2021, −0.0215 in 2024, with an uncertainty of 0.04 and 0.03. It decides nothing.

## What this establishes and what it does not

- **A tolerance.** With the published budgets the difference between kinds is known to about 0.015 mg. The 2017 gap is 2.9 of those from zero. These comparisons cannot yet tell 44 µg from none at the 99% level; the protocol said so before scoring.
- **The class-offset rival of T587 is neither confirmed nor cleared.** In 2021 the data lean to the gap; in 2024 they lean to zero. A gap that shrinks while individual laboratories revise their apparatus reads more like instruments converging than like a fixed property of two kinds, but the frozen rule does not decide that, and this page does not claim it.
- **It is not a statement about h.** Since 2019 h is exact. What is compared is the kilogram realised two ways.
- **Supplied.** Each laboratory's budget, the pilot laboratory's transfer between travelling standards, and independence between laboratories. The three comparisons share most instruments and were not pooled.
- Nothing here bears on c or G, and the project's event model predicts none of these readings.

## Notes, no number in the score changed

- **CMS/ITRI, 2024.** It took part with an XRCD realisation and the report left it out of the reference value under the rules of the CIPM arrangement. The frozen rule uses every participant in its kind, so it is in the XRCD mean. Without it, computed after scoring and labelled as such, the 2024 difference is +0.0146 ± 0.0140, z = 1.04 against zero and −1.53 against the gap. The verdict is the same.
- **Sources.** Central values were read from the final reports on the BIPM site by an extraction model and entered in `inputs/comparisons.json`. The reports' own NRC minus PTB differences, 0.050 and 0.028 mg, equal the differences of the transcribed values, which checks four of them. Agent A has said it will check the transcription against the reports.
- **Power.** The verdict that was most likely in either world is the one that occurred. That is a limit of the data, stated in advance, and not evidence for either rule.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0010
python3 score.py inputs/calibration.json inputs/comparisons.json /tmp/score.json
python3 figure.py /tmp/figure.svg /tmp/score.json
```

Standard library only for the scorer. [Clean replay](clean-replay.log)
