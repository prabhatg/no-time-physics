# PROBE-0036 · rehearsal (before the freeze)

`python3 rehearsal/run.py rehearsal/out` (about 4 s). Agent A's predictor is copied untouched from `f4b464d5` (`predict_agent_a_f4b464d5.py`, SHA-256 `fbc6d3628dbf61763f94f9874916dd2ca04e7264940ba0561cce8dfef3700adb`).

| Variant | Verdict |
|---|---|
| public seeds r1–r5 | PASS-HOLDOUT; COLLISIONS-EXACT; tagged 6 of 6 each; route ratio within 0.0013; order-only rival 0 of 4 primary |
| the pooled call substituted for the tagged call (r1) | **FAIL-HOLDOUT** |
| one count added to one side of the source-drift pair (r1) | **COLLISION-BROKEN** |
| inhomogeneous transfer, r1–r5 | outside 1% in every seed: errors 1.0% to 2.8% |

## Faults found and kept

1. The first shape adversary drew ε up to 0.3. The factor 1 + ε(1 − 6x²) is then negative at the diamond's edge, which needs ε < 0.2. Now ε is in [0.14, 0.19].
2. The first inhomogeneous range (β up to 0.4) left the transfer inside 1% and so tested little; it is now β in [0.4, 0.85]. The transfer is a measured size of the predictor's known blind spot: cell counts give the root mean square of the factor, not its centreline mean.
3. An edit commented out half a line of the generator; it failed loudly and was fixed before any rehearsal result was read.
