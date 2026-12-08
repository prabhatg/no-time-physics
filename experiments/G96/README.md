# Replay G96 · sourced scalar clocks and radar

[Result](result.md) · [Frozen experimental protocol](protocol.md) · [Environment](environment.txt) · [Checks](checks.csv)

From this directory run `bash replay.sh`. It hashes the original protocol, inputs and forecasts, reconstructs the SHA-1 Git trees and commit bodies specified by [locks.json](locks.json), and reruns the calibration, predictions, measurements and figure in a fresh temporary directory. All saved tabular results are compared field by field. The two preserved pre-score commits contain unchanged flat files; Git blobs and trees can be reconstituted from the source bytes and the listed paths. A separate repository download is unnecessary.

To run stages manually, supply the same output directory to `python3 predict.py /tmp/G96-run`, `python3 measure.py /tmp/G96-run` and `python3 figure.py /tmp/G96-run` in that order. T32_source_ledger.csv is byte-identical to T32 output. G95_calibration.csv, G95_fitted.csv and G92_standards.csv are the inherited measurement fixtures. field_sites.csv and measurements.csv are downstream handoffs.

[Input definition](inputs.json) · [Calibration](calibration.csv) · [Original forecast](forecast.csv) · [Measured outputs](measurements.csv) · [Figure](figure.svg)
