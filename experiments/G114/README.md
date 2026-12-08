# Replay G114

Run `bash replay.sh` in this directory. Python verifies every frozen input, reruns the predictor and scorer in a fresh temporary directory, and compares the forecasts, raw measurements, checks and figure with the archived files. CSV values are compared numerically where platform rounding differs. The Git bundle contains the pre-score protocol and forecast revisions listed in locks.json. To inspect the original history, run `git clone ./lock_history.bundle /tmp/snapshot-G114` into an unused directory, then read its log.

[Protocol](protocol.md) · [Result and raw evidence](result.md) · [Forecast](forecast.csv) · [Measurements](observations.csv) · [Checks](checks.csv) · [Figure](figure.svg) · [Environment](environment.txt) · [Lock receipts](locks.json)

Supplementary exact algebra: run `lean formal/Witness.lean` using Lean 4.19.0 and `python3 formal/check.py` using Z3 4.13.3. The named theorem and solver query specify their scope. The numerical model as a whole is independently replayed above.
