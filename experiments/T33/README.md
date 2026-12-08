# Replay T33 · dimensionless action transfer

[Result](result.md) · [Frozen experimental protocol](protocol.md) · [Environment](environment.txt) · [Checks](checks.csv)

From this directory run `bash replay.sh`. It hashes the original protocol, inputs and forecasts, reconstructs the SHA-1 Git trees and commit bodies specified by [locks.json](locks.json), and reruns the calibration, predictions, measurements and figure in a fresh temporary directory. All saved tabular results are compared field by field. The two preserved pre-score commits contain unchanged flat files; Git blobs and trees can be reconstituted from the source bytes and the listed paths. A separate repository download is unnecessary.

To run stages manually, supply the same output directory to `python3 predict.py /tmp/T33-run`, `python3 measure.py /tmp/T33-run` and `python3 figure.py /tmp/T33-run` in that order. mechanical.csv stores the signed static gaps. action_ratios.csv holds the held-out B and A one-pulse phase readbacks. The forecast and rival probabilities were frozen before amplitude propagation.

[Input definition](inputs.json) · [Calibration](calibration.csv) · [Original forecast](forecast.csv) · [Measured outputs](measurements.csv) · [Figure](figure.svg)
