# G148 · Replay

Run `bash replay.sh` from this directory with Python 3, NumPy, SciPy and Matplotlib. The command regenerates [observations.csv](observations.csv), [checks.csv](checks.csv) and [figure.svg](figure.svg) from [run.py](run.py) and [ladder.py](ladder.py). Experiment inputs and selection rules are in the [frozen protocol](protocol.md). All cases are deterministic. Compare physical observables to the thresholds in checks.csv across numerical-library versions. Differences at roundoff are expected.

Read [result.md](result.md) for the observed values, controls, and limitations. The simulated ensemble probabilities, transfer moments and energies use the normalization in the protocol. A shared per-edge coupling is an input. [Hamiltonian gauge theory benchmark](https://doi.org/10.1103/PhysRevD.11.395)

[Exact circulation algebra](formal/README.md)
