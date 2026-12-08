# Replay T36

[Protocol](protocol.md) · [Report](result.md) · [Environment](environment.txt)

Run `bash replay.sh` in this directory. The script verifies the SHA-256 entries in [locks.json](locks.json), regenerates the prediction stage and scores it in a fresh directory. It compares all generated data tables and check outcomes, and regenerates [the figure](figure.svg). Numeric comparisons use 1e−9 absolute and 1e−8 relative tolerance where portable text differs. Actual reference replay reproduced all outputs byte for byte. None of the files needs an external Git repository to run.

The independent protocol and forecast commits were 550fc35b005451699cbf3d15bfbdb3c730e362ee and 29045dc17d03610e58936927d8ccea2a176a6b13, respectively. The [portable Git bundle](lock_history.bundle) includes the frozen commits. The raw SHA-256 entries also work without Git.

Calibration input copies: [tag_calibration.csv](tag_calibration.csv), [T28_calibration.csv](T28_calibration.csv), [G93_predictions.csv](G93_predictions.csv). T31 measured visit/mass spin gains, T28 collision calibration and G93 carrier settings. Forecast-stage evidence: [forecast.csv](forecast.csv). Scored evidence: [readings.csv](readings.csv), [motion.csv](motion.csv) and [all checks](checks.csv).
