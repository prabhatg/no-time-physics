# Replay G102

Run `bash replay.sh` from this directory. It checks every SHA-256 in [locks.json](locks.json), runs the predictor and evaluator into a new temporary directory, compares all frozen and measured CSV rows and check flags to the saved results, and regenerates figure.svg. Historical scratch Git IDs in the lock document the original protocol/forecast order. The archive contains the actual hashed files; replay requires no access to that Git database.

The [prediction code](predict.py) computes Jordan–Wigner covariance and contiguous-block spectra. The [observation code](score.py) independently evolves a 64-dimensional circuit with explicit partial traces. The [frozen protocol](protocol.md) defines the cases, controls and primary thresholds. The [report](result.md) explains the [figure](figure.svg), limits and replay evidence.

Use `python predict.py --out /tmp/G102-forecast` and `python score.py --forecast /tmp/G102-forecast --out /tmp/G102-readings` to expose separate temporary outputs. Calibration inputs named for other checkpoints are included as fixed copies.

Optional formal checks use Lean 4.19.0 and Z3 4.13.3.0. From the formal subdirectory run `lean Witness.lean` and `python check.py`. Their exact scope is the one-bond exchange calibration and bare excitation conservation of the occupation-level mixer; these statements do not formalize the full chain echo or entropy dynamics. [Lean statements](formal/Witness.lean) · [SMT query](formal/witness.smt2) · [Lean log](formal/lean.log) · [Z3 log](formal/z3.log)
