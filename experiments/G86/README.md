# Replay G86
Extract into a fresh writable directory and run `bash G86/replay.sh`. Use the Python, SciPy, NumPy and matplotlib versions in environment.txt. The sparse exponential grid can take a few minutes. No sampled trajectories. Seeds 860017 and 860018 fix the sparse numerical norm estimates.

| Code | Output |
|---|---|
| run.py and g84_model.py | records.csv, checks.csv, frozen_predictions.csv, barrier_check.csv, heads.csv, ledger.csv |
| separation.py | separation.csv and separation_checks.csv |
| figure.py | G86_reflected_commit.png |
| first_run/ | failed numerical invocations and traceable source snapshots |

Preregistration and separation protocols were frozen separately. In records.csv commit is the all-launch mass at the specified port with a token beyond its ready site, terminal_token further requires site 8 or greater, and commit_blank_writer requires the original writer state to be blank. Head readouts are unconditional held-source snapshots, computed on identical initial apparatus.
