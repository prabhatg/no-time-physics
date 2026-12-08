# Replay T37

[Protocol](protocol.md) · [Report](result.md) · [Environment](environment.txt)

Run `bash replay.sh` in this directory. The script verifies the SHA-256 entries in [locks.json](locks.json), regenerates the prediction stage and scores it in a fresh directory. It compares all generated data tables and check outcomes, and regenerates [the figure](figure.svg). Numeric comparisons use 1e−9 absolute and 1e−8 relative tolerance where portable text differs. Actual reference replay reproduced all outputs byte for byte. None of the files needs an external Git repository to run.

The independent protocol and forecast commits were 817150a86ab63b7eb7322427d74efd6cb2201bb9 and 93eb994fead6b4bc1fb1f5515d8717e552f75def, respectively. The [portable Git bundle](lock_history.bundle) includes the frozen commits. The raw SHA-256 entries also work without Git.

Calibration input copies: [T28_calibration.csv](T28_calibration.csv), [G95_fitted.csv](G95_fitted.csv). T28 material rest phases and G95 external numerical scale. Forecast-stage evidence: [inertia.csv](inertia.csv), [A_reference.csv](A_reference.csv), [forecast.csv](forecast.csv). Scored evidence: [readings.csv](readings.csv) and [all checks](checks.csv).
