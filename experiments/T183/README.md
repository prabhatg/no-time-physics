# T183 · Repairing a missed or reversed crossing

Infer both individual phases using the first reference reading, wrapped second oscillator and terminal spring displacement. Preserve the depleted-bank cases.

[Protocol and assumptions](protocol.md) · [Report](result.md) · [Figure](figure.svg) · [Per-model totals](summary.csv) · [Numerical scores](scores.csv) · [Observations](observations.csv)

Run `bash replay.sh` from this directory with the Python version in [environment.txt](environment.txt). The replay regenerates every file named in [replay-targets.txt](replay-targets.txt). The Git bundle contains the protocol, numerical forecast and result commits. The archive root has the same file layout.

This decoder works after the encounter. Its pre-launch branch predictions are in [branch-forecast.csv](branch-forecast.csv); individual decoder outputs are in scores.csv.
