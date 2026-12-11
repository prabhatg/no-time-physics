# PROBE-0037 · rehearsal (before the freeze)

`python3 rehearsal/run.py rehearsal/out` (about 20 s) and `python3 rehearsal/null_check.py rehearsal/out/null_check.json` (about 13 s).

The predictor here is **Agent B's stand-in** (`predict_b_standin.py`, SHA-256 `469b363312f9284d08f7849283e34f80fccbbfac973fd61962ab5263c902127f`). It is not scored. Agent A writes and commits the scored forecasts.

| Variant | Verdict |
|---|---|
| public seeds r1–r5 | PASS-HOLDOUT; BASELINE-BIASED; CONSISTENCY-AS-REGISTERED; COLLISIONS-EXACT; transfer: E2 within 1%, E1 outside 1%, flagged |
| volume-only call substituted for E1 and E2 (r1) | **FAIL-HOLDOUT** (E1 and E2 fail) |
| one L count added to one side of the gain-law pair (r1) | **COLLISION-BROKEN** |
| V counts of one primary route × 0.85, an unregistered single-channel gain (r1) | **FAIL-HOLDOUT (E1 FAIL, E2 PASS); CONSISTENCY-NOT-AS-REGISTERED** |

## Margins on r1–r5

- **Primary errors:** E1 at most 0.33% and E2 at most 0.41%, on either clock.
- **Route ratios:** within 0.40%.
- **Volume-only baseline:** off by at least 4.5% in every primary run.
- **Transfer:** E2 within 0.44%; E1 off by 2.4% to 6.3%.
- **Consistency test:** consistent routes have smallest gate p-values from 0.045 to 0.98. Case-2 routes give p below 1e-80 (reported as 0). The transfer route gives p from 2e-17 down to below 1e-80.

## Size and power of the consistency test (`out/null_check.json`)

- **True exposures, 1,500 gates:** rejection rates 0.052, 0.012 and 0.0013 at 0.05, 0.01 and 0.001.
- **Estimated exposures with the frozen 27-point maximum, 150 gates:** 0.013, 0 and 0, conservative.
- **Smallest registered departures:** 200 of 200 gates flagged at the frozen per-gate level of 0.00025.

## Design choices (kept for the record)

- **β range.** The first range for the inhomogeneous β was T627's [0.4, 0.85]. At β = 0.4 the gate mismatch is only 2.7%, near the test's single-gate detection edge. The frozen range is [0.55, 0.85] (mismatch 5.0% to 12.0%), chosen from the analytic formula A2/A1² = 1 + β²/6 when design.json was written, before the first rehearsal run.
- **Calls schema.** One schema with three rivals (E1, E2, volume_only), so that a refusal of one estimator is scored as a miss of that estimator only.
