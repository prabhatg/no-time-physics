# PROBE-0001 rehearsal · unscored commissioning run

Public seed 20261209, marker phases 3.0, 1.0, −1.0 and 2.0 rad, every truth revealed in `hidden-rehearsal.json`. It exercises the whole chain on known answers. It adds no count and no evidence, and its phases differ from the scored run.

| File | Role |
|---|---|
| `raw-counts.json`, `derived-inputs.json`, `derived-draws.npz` | prediction inputs in the scored format |
| `outcomes.json`, `ledger.npz` | holdout outcomes and per-issue ledger in the format released at scoring |
| `forecast.json` | Agent B's sealed predictor applied to the rehearsal inputs: candidate, R1, R2, R3, and control forecasts |
| `score.json` | output of `evaluator/score.py` |
| `coverage-study.json` | 24 further throwaway replicates, statistics only |

Rehearsal result: candidate χ² 21.45 on the registered echo (limit 37.57) and 14.62 on the quadrature echo (limit 23.21). R1 and R2 are rejected on both. R3, which drops only the quadrature of the record, has χ² 22.09 on the registered echo and 1463.96 on the quadrature echo. In the 24-replicate study the candidate's mean χ² was 20.6 and 9.7 against expectations of 20 and 10, with no exceedance; R3 stayed inside the registered region in 18 of 24 replicates and was never inside the quadrature region.

The generator of hidden truths, the apparatus and the predictor are sealed until scoring; their hashes are in `../commitments.json`.
