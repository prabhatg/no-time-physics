# Replay G171

Run `bash replay.sh` with [the documented numerical environment](environment.txt) to regenerate the [observations](observations.csv) and [figure](figure.svg). Numerical tolerances and selectors appear in the [frozen protocol](protocol.md). The [registered physical input selector](inputs/selector.json), [80 held T102 rows](transfer.csv), [source and transfer digests](provenance.json), [instrument code](run.py), [common operations](apparatus.py) and [scientific interpretation](result.md) are self-contained. No refitting or Internet access is needed.

The separate collision-ring transport test has its own [calibration, measurements and replay](kinetic/README.md).
