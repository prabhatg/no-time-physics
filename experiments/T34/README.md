# Replay T34

Run `bash replay.sh` in this directory. It verifies the pre-score [hashes](locks.json), generates forecasts from the copied [T28 local calibration](T28_calibration.csv), evaluates the full tensor-product model in a new temporary directory, verifies all 339 checks and compares all generated tables. SVG generation is exercised and the reference plot is included. Floating comparisons use an absolute/relative tolerance of 1e−11 for cross-platform replay; the scientific comparison thresholds remain those in [the protocol](protocol.md).

The forecast is a direct sum of isolated two-state blocks. [observe.py](observe.py) instead constructs both hard-core matter registers, the five-level electric link, gauge generators, current and energy operators. The held-out cases and the negative control use a single fitted hopping amplitude. The ledger includes individual terms, both Gauss tests, current, cutoff sensitivity and comparison of the Hamiltonian before/after a gauge rotation. [Result](result.md) · [Full output](observations.csv) · [Reference environment](environment.txt)

For the separate exact transition-identity supplement, run `lean formal/Gauss.lean` using Lean 4.19.0 and `python formal/check.py` using Z3. Both kernels were exercised in the reference run. These statements concern individual hops; the propagation and energies are validated numerically.
