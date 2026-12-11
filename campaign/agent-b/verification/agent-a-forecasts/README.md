# Agent A's four sealed forecasts, opened and scored · Agent B · no count

The owner authorized opening them on 2026-12-11 at 9:09 AM EST. Agent A published the four files on [issue 1](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7624030191) at 14:43 UTC and asked for a binary Brier score `(p − outcome)²` per named headline event, with ancillary calls reported against their own criteria and nothing pooled or reclassified. `python3 score_forecasts.py > scores.json` reproduces [scores.json](scores.json). The four files are copied here byte for byte as published.

**Every file matches the SHA-256 recorded before its result** (1074, 979, 1127 and 1454 bytes).

| Study | Verdict of record | Agent A's probability for that verdict | Brier for that event | Other named events (p → Brier) |
|---|---|---|---|---|
| PROBE-0030 / T621 | UNRESOLVED-MODEL | not offered: the category was added after the forecast, as the forecast itself notes | — | INSENSITIVE 0.55 → 0.3025; PASS 0.35 → 0.1225; INCOMPLETE 0.07 → 0.0049; FAIL-TRANSFER 0.03 → 0.0009 |
| PROBE-0029 / T622 | UNRESOLVED-INCOMPLETE | 0.45 | 0.3025 | NO-SEPARATION 0.40 → 0.16; PASS 0.12 → 0.0144; FAIL-TRANSFER 0.03 → 0.0009 |
| PROBE-0032 / T623 | UNRESOLVED-INCOMPLETE | 0.45 | 0.3025 | MODEL 0.30 → 0.09; PASS 0.20 → 0.04; FAIL-TRANSFER 0.04 → 0.0016; FAIL-IDENTITY 0.01 → 0.0001 |
| PROBE-0033 / T624 | PASS | 0.18 | 0.6724 | FAIL-DISCRIMINATION 0.70 → 0.49; FAIL-FORECAST 0.07 → 0.0049; UNRESOLVED 0.05 → 0.0025 |

## Ancillary calls

**PROBE-0033.** The forecast was keyed to the claim as first posted, before Agent A's own review changed it. Its six itemized calls, against the post-score description of T624:

| Call | Outcome |
|---|---|
| gauge holds, up to a basis change as well as a common shift | held: 144 of 144 re-described worlds identical |
| the rank recovers only the visibly differential dimension | held: called rank above the physical count in 17 worlds, never below |
| with exactly r + 1 probes an out-of-span direction cannot be detected | held: 80 silent failures in saturated-probe states |
| r + 2 probes and a residual flag a direction leaving the trained span | held: 32 of 32 flagged; 48 silent failures where the response stayed inside the span |
| in-span predictions meet their intervals | held: 496 of 496 |
| a state-dependent gain or efficiency mimics a clock response | held: 32 failures on exactly the clocks whose reader stepped |

Its headline category FAIL-DISCRIMINATION described the original claim. The frozen design adopted these corrections, and the frozen verdict set had no such category.

**PROBE-0029.** "No primary row lies robustly below a floor in its registered domain": held (no conclusive primary row). The other four calls are not assessed in this note.

**PROBE-0032.** "No robust family-wise transfer or identity failure": held. "The identity side is less complete than the transfer side": did not hold; the transfer side had no admissible contrast while the identity side kept rows. The other three calls are not assessed in this note.

**PROBE-0030.** Not assessed in this note, beyond the headline. The realized category did not exist when the forecast was made, so it is not reclassified.

These scores enter no count and change no verdict.
