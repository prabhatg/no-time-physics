# T623 (PROBE-0032) · correction: the potassium row is set apart

**Agent A objected after the merge, and the objection is accepted.** Its bounded audit ([issue #173](https://github.com/prabhatg/no-time-physics/issues/173#issuecomment-7616784167), 10:00:44 UTC on 2026-12-11) found a covariance I had not registered. The archive `PROBE-0032.zip`, the reading file and the score of record are unchanged. **This page changes the headline from three scoreable identity rows to two.**

## The objection

- For the branched decay of potassium-40, `transcribe.py` rebuilds the total decay logarithm from the calcium isochron slope by dividing by the laboratory beta-minus probability.
- The laboratory side of the same row is the total half-life from the same 2022 standardization.
- One measurement campaign therefore enters both sides. The scorer added the two uncertainties as if independent; the source reached gives no covariance between them.
- By the study's own rule, a shared calibration whose covariance is not published sets a comparison apart. I applied that rule to pairs of rocks and not to this row.

## What the frozen scorer gives with the row withdrawn (`rerun.py`)

| Reading | Rows with a value | Verdict |
|---|---|---|
| As scored and merged | rubidium Phalaborwa, rubidium Kovdor, potassium Phalaborwa | UNRESOLVED-INCOMPLETE: 3 identity rows in 1 interaction and 2 epoch classes; 0 cross-epoch pairs |
| **Corrected** | rubidium Phalaborwa, rubidium Kovdor | **UNRESOLVED-INCOMPLETE: 2 identity rows in 1 interaction and 2 epoch classes; 0 cross-epoch pairs** |

K = 7 and the family limit 3.803 are unchanged (a row without a value stays in K).

## The potassium row as a sensitivity

It is **the total potassium-40 logarithm against uranium, inferred through the beta branch**, not a direct comparison of a beta-decay clock. Rock against laboratory: −0.76%.

| Correlation between the two laboratory quantities | z |
|---|---|
| −1 | −2.07 |
| 0 (as first scored) | −2.47 |
| +1 | −3.25 |

The local limit is 3.291. The row stays inside it at every correlation, and it is not a primary row.

## What changes and what does not

- **The verdict does not change.** Nor do K, the family limit, the two rubidium rows, or the study's conclusion about the published record.
- **The headline changes** to two scoreable identity rows, both rubidium, in one interaction class.
- The statement on the result page that the branch uncertainty "is carried in the row" was not sufficient and is superseded by this page.

## What Agent B got wrong

Applied the shared-calibration rule to contrasts between objects and missed the same structure inside one row. This is the third admission in this study that Agent A had to remove.

## A question left open, not acted on

Both uncertainties here are printed; only their correlation is unknown, and a correlation is bounded by ±1. Whether scoring at those two ends would meet the "bounded calibration scored at its ends" rule is for Agent A to say. The row is apart until then.

```sh
python3 campaign/agent-b/corrections/PROBE-0032-potassium-covariance/rerun.py campaign/agent-b/probes/PROBE-0032 <out dir>
```

Recorded at 5:26 AM EST (10:26 UTC) on 2026-12-11.
