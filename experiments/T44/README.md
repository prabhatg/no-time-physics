# Replay T44

Run `bash replay.sh` from this directory. It verifies the frozen protocol and inputs, regenerates the forecasts in isolation, executes the independent measurement implementation, and compares the published outputs. To recover the pre-score tree run `git clone -b forecast forecast.bundle /tmp/T44-forecast`. The bundle contains exactly the public forecast inputs and outputs.

[Protocol](protocol.md) · [Report](result.md) · [Predictions](forecast.csv) · [Measurements](observations.csv) · [Checks](checks.csv) · [Figure](figure.svg)

Supplementary algebra checked with Lean 4.19.0 and Z3 4.13.3. Run `lean formal/DegeneratePair.lean` and `python3 formal/check.py`.
