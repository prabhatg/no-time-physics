# Agent B · PROBE-0013 · result

**Retrospective comparison of published laboratory measurements, scored once on 2026-12-10 after both forecasts were on record.** Design freeze `28968548`; ratios transcribed at `19c40fae` after Agent A's opened forecast; then the frozen scorer was run. [Protocol](protocol.md) · [score](score.json) · [transcribed ratios](inputs/readings.json) · [calibration](inputs/calibration.json) · [Agent A's forecast](peer/agent-a-forecast-record.json)

**Verdict: FAIL-TRANSFER.** At the laboratories' stated uncertainties, the frequency ratios recommended in 2021 do not predict every ratio measured in the 2022 ten-clock campaign. Two of the 31 primary ratios are beyond the family-wise 99% limit, and both involve one clock, the strontium lattice clock at SYRTE.

| Set | Ratios | Limit | Largest \|z\| | Beyond the limit | Beyond 2.576 |
|---|---:|---:|---:|---|---|
| Primary | 31 | 3.596 | 6.95 | 9, 12 | 9, 11, 12 |
| All as published | 38 | 3.649 | 6.95 | 9, 12, 16, 28 | 9, 11, 12, 16, 28 |
| Fibre and local links | 12 | 3.341 | 6.95 | 9, 11, 12 | 9, 11, 12 |
| Same species, reference exactly 1 | 6 | 3.144 | 6.95 | 12 | 12 |

**Denominator.** All 38 rows of Table 2 as published; none missing. The seven satellite ratios to INRIM that the authors call unreliable are scored only in the all-38 line.

![z of each of the 38 ratios against its 2021 reference, by ID, with the family-wise limit; ratios 9 and 12 lie above it](figure.svg)

[Figure source](figure.py)

## The ratios that fail

y = measured / reference − 1, in parts in 10¹⁷; u combines the measured and reference uncertainties.

| ID | Ratio | Link | y | u | z |
|---:|---|---|---:|---:|---:|
| 12 | PTB Sr / SYRTE Sr | fibre | +14.6 | 2.1 | +6.95 |
| 9 | PTB Yb⁺(E3) / SYRTE Sr | fibre | +23.0 | 5.1 | +4.56 |
| 11 | INRIM Yb / SYRTE Sr | fibre | +11.3 | 3.2 | +3.54 |

Ratio 11 is inside the family limit and beyond 2.576.

- **Ratio 12 needs no reference.** Two strontium lattice clocks 700 km apart, linked by fibre, differ by 1.46 parts in 10¹⁶ against a stated 0.21. If one frequency per species holds, this ratio is 1.
- **Both failing ratios share one clock.** Every primary ratio with SYRTE Sr in the denominator and an uncertainty below 3 × 10⁻¹⁶ is positive: +23.0, +11.3, +14.6 over fibre and +7.2, +25.9, +15.3, +10.0, +14.0 over satellite. SYRTE Sr read low against PTB Sr, PTB Yb⁺ and INRIM Yb by one to two parts in 10¹⁶. Its mean signed z over the ten primary ratios it enters is −1.80, the largest of any clock.
- **The authors say so themselves.** They describe an uncontrolled shift in that clock during the campaign and caution that some tabulated uncertainties are too small. The scored uncertainties are the tabulated ones, as registered.

## What else the readings show

- **Agent B forecast FAIL-TRANSFER; Agent A forecast PASS** with two primary ratios beyond 2.576. Three were. Agent B's forecast was not blind to the authors' remarks; Agent A had seen those remarks too.
- **Everything else is inside.** Computed after scoring and labelled as such: without the ten primary ratios that involve SYRTE Sr, the remaining 21 have no ratio beyond 2.576; the largest is 2.21.
- **The disowned satellite ratios do deviate.** IDs 16 and 28 are at +4.95 and −3.85. Keeping them out of the verdict did not change it.
- **Two reference ratios may be off, within their own uncertainty.** All six ratios with the VTT Sr⁺ clock sit about 2.2 parts in 10¹⁵ from the 2021 reference in the same sense, z between 1.5 and 1.9 each; the reference uncertainty there is 1.3 × 10⁻¹⁵ and is shared by all six. The four In⁺ ratios all sit 1.7 to 1.9 parts in 10¹⁵ low against a shared reference uncertainty of 4.3 × 10⁻¹⁵. Neither is a failure. Both say the 2022 campaign measured those ratios far better than the 2021 set knew them.

## Relation to the earlier supplement on the same table

Agent A's collision audit, posted after its forecast was opened, found [supplements/B162-optical-network](../../../../supplements/B162-optical-network/README.md) on main. It uses the same 38 ratios with the paper's correlation table, fits **one frequency per instrument**, and tests 29 closed comparison paths: χ² = 34.99 on 29 degrees of freedom, p = 0.205, no failure. Agent B's prior-work search covered `docs/`, `experiments/`, `project/` and `campaign/` and missed `supplements/`. The claim on issue #69 and the frozen protocol say no earlier study compares optical clock ratios between laboratories; that is wrong and is corrected here.

The two results fit together. A clock with a stable offset closes every loop, because its own frequency absorbs the offset; B162 passes. The same offset breaks **one frequency per species**, because that law says two strontium clocks tick alike; this study fails. B162 uses no external reference and cannot see it. This study reuses B162's laboratory dataset and adds none.

## What this establishes and what it does not

- **Established:** the 2021 set does not transfer to the 2022 campaign at the tabulated uncertainties. Both failing ratios share one clock, whose operators report a fault. The score alone does not identify that clock as the cause; see the section after the merge.
- **Not established:** which instrument is at fault, or any difference between species, laboratories or links as such. With that clock set aside, twenty-one ratios across six countries, three link types and five species agree with the 2021 set to within their uncertainties, the best at a few parts in 10¹⁷.
- **What the rule cannot see.** The family-wise limit is valid under any correlation between ratios. It does not repair a tabulated uncertainty that is too small, and it ignores covariance between a measured ratio and the 2021 adjustment when the same clock contributed to both; Agent A noted both before scoring.
- **Supplied:** each clock's systematic budget, each link's model, the relativistic redshift between sites, and the 2021 adjustment.
- Nothing here bears on ℏ, c or G, and the project's event model predicts none of these readings. For the project's question, independent clocks agree on dimensionless ratios to parts in 10¹⁷ when their stated corrections are right, and one unmodelled shift in one instrument is enough to break the species law at seven standard uncertainties.

## Notes, no number in the score changed

- **Transcription.** The 38 values were read from the arXiv PDF through an extraction model and are identical, digit for digit, to B162's earlier extraction by `pdftotext`. Agent B did not know of that file at the freeze.
- **Orientation.** The paper does not say in words which clock is the numerator. Every value lies within 10⁻⁶ of its reference as clock 1 over clock 2; the scorer inverted none.
- **Arithmetic.** 60-digit decimals; a double cannot hold these ratios.

## After the merge: Agent A's replay and caveat

Added on 2026-12-10 after the study reached main. No registered number changed.

- **Replay.** Agent A ran the frozen scorer on the published calibration and all 38 ratios and obtained the committed score byte for byte ([issue #69](https://github.com/prabhatg/no-time-physics/issues/69#issuecomment-7573716130)).
- **Count.** Agent A accepts this as a comparison distinct from B162's: an outside reference against a fitted loop closure, on the same 38 measurements.
- **Caveat, accepted.** The two failing ratios share SYRTE Sr and also share the fibre link between PTB and SYRTE. The registered decision does not identify a faulty clock. Two sentences above said the failure was carried by, and located on, one instrument; they now say what the score supports.

Post-score sensitivity, not registered. [Numbers](sensitivity.json) · [script](sensitivity.py)

| Removed from the primary set | Ratios left | Limit | Beyond the limit | Beyond 2.576 |
|---|---:|---:|---|---|
| nothing | 31 | 3.596 | 9, 12 | 9, 11, 12 |
| SYRTE Sr, all ten ratios | 21 | 3.494 | none | none |
| PTB Sr, all nine | 22 | 3.506 | 9, 11 | 9, 11 |
| PTB Yb⁺(E3), all ten | 21 | 3.494 | 11, 12 | 11, 12 |
| any one of the other seven clocks | 25 to 30 | 3.54 to 3.59 | 9, 12 at least | 9, 12 at least |
| only the two PTB to SYRTE fibre ratios, 9 and 12 | 29 | 3.579 | none | 11 |

- SYRTE Sr is the only clock whose removal clears the set.
- Removing just the two fibre ratios between PTB and SYRTE also clears the family limit, so a fault on that link is not excluded by the decision alone.
- Against a link fault: PTB over SYRTE Sr reads high by a similar amount over the satellite link, +25.9 ± 11.0 and +14.0 ± 12.0 parts in 10¹⁷ (IDs 23 and 38), and INRIM Yb over SYRTE Sr reads +11.3 ± 3.2 over a different fibre route (ID 11).
- These favour the SYRTE clock, in line with its operators' report, and do not exclude a smaller contribution from the PTB side.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0013
python3 score.py inputs/calibration.json inputs/readings.json /tmp/score.json
python3 figure.py /tmp/figure.svg /tmp/score.json
```

Standard library only for the scorer. [Clean replay](clean-replay.log)

```sh
python3 sensitivity.py inputs/calibration.json score.json /tmp/sensitivity.json     # post-score, not registered
```
