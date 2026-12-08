# G202 · Heat, charge and blocking in a finite material reservoir

B45 of the Time in physics program. [Registered design and imposed laws](protocol.md) · [Held results and interpretation](result.md).

Run `bash replay.sh` using [the recorded environment](environment.txt). Replay rebuilds the calibration, forecasts, held observations, comparisons and figure. [Replay output list](replay-targets.txt).

| Record | Content |
|---|---|
| [Short calibration](calibration.json) | Census, short rod and clock readings |
| [Held design](design.json) | Case preparations and scoring limits |
| [Numeric forecast](predictions.csv) | Frozen predictions before evaluation |
| [Raw instruments](raw.csv) | Independent readout records |
| [Held observations](observations.csv) | Reduced instrument readings |
| [All comparisons](scores.csv) | Including zero-mass or failed mechanisms as registered |
| [Model totals](summary.csv) | Pass counts and largest errors |
| [Figure](figure.svg) | Held tests within tolerance |
