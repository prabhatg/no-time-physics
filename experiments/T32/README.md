# Replay T32 · finite energy exchange and Ramsey readout

[Result](result.md) · [Frozen experimental protocol](protocol.md) · [Environment](environment.txt) · [Checks](checks.csv)

From this directory run `bash replay.sh`. It hashes the original protocol, inputs and forecasts, reconstructs the SHA-1 Git trees and commit bodies specified by [locks.json](locks.json), and reruns the calibration, predictions, measurements and figure in a fresh temporary directory. All saved tabular results are compared field by field. The two preserved pre-score commits contain unchanged flat files; Git blobs and trees can be reconstituted from the source bytes and the listed paths. A separate repository download is unnecessary.

To run stages manually, supply the same output directory to `python3 predict.py /tmp/T32-run`, `python3 measure.py /tmp/T32-run` and `python3 figure.py /tmp/T32-run` in that order. source_ledger.csv retains all three spatial credits/debits per case. energy_budget.csv retains ensemble-level bond, tag, active and record energies.

[Input definition](inputs.json) · [Calibration](calibration.csv) · [Original forecast](forecast.csv) · [Measured outputs](measurements.csv) · [Figure](figure.svg)
