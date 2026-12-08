# Replay G100

[Protocol](protocol.md) · [Report](result.md) · [Environment](environment.txt)

Run `bash replay.sh` in this directory. The script verifies the SHA-256 entries in [locks.json](locks.json), regenerates the prediction stage and scores it in a fresh directory. It compares all generated data tables and check outcomes, and regenerates [the figure](figure.svg). Numeric comparisons use 1e−9 absolute and 1e−8 relative tolerance where portable text differs. Actual reference replay reproduced all outputs byte for byte. None of the files needs an external Git repository to run.

The independent protocol and forecast commits were 0a54e4ad5af5d12c4cda598469927ff2667d05d0 and 3b83f86c950ce7ecd00142b29874bcfa9fe92c57, respectively. The [portable Git bundle](lock_history.bundle) includes the frozen commits. The raw SHA-256 entries also work without Git.

Calibration input copies: [G92_standards.csv](G92_standards.csv). G92 independently calibrated one-tile local counter scale. Forecast-stage evidence: [calibration.csv](calibration.csv), [forecast.csv](forecast.csv). Scored evidence: [readings.csv](readings.csv) and [all checks](checks.csv).
