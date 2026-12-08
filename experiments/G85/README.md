# Replay G85
From a fresh extraction run `bash G85/replay.sh`. Reference Python and numeric-library versions are in environment.txt. No random draws.

| Code | Evidence |
|---|---|
| run.py and g84_model.py | writer_results.csv and writer_branches.csv give inherited scattering. latch.csv and readout.csv give release probabilities, old-record survival and resources. heads.csv and head_changes.csv hold the settled weak-field comparison. |
| encounter.py | encounter.csv gives exact independent trigger averages, quadrature and trigger budget. |
| figure.py | G85_commit_and_echo.png |

Separate checksums freeze the primary and autonomous-arrival protocols. In readout.csv, early_false_per_launch pertains to the deliberately premature routing control. True commits and reflected false commits use the original launch denominator. The old_F_survival column conditions on a prepared existing F and uses the independent incoming-probe calculation.
