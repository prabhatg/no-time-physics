# Reproduce G147

Run `bash replay.sh` here. The script reads [the frozen settings](inputs/cases.json), regenerates [the measurements](observations.csv) and [figure](figure.svg), and checks the direct contact solution against independent seven-site wave matching. [Frozen question and scoring](protocol.md) · [Findings](result.md) · [Numerical environment](environment.txt)

`model.py` implements the Hamiltonian, scattering, finite-difference checks and readouts. `run.py` selects this checkpoint and reports its registered observations. Floating arithmetic can differ at the final digits on another BLAS or platform. The protocol gives the tolerances. All values are simulated.
