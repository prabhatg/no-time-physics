# Replay T17

[Experiment report](T17_result.md) · [Prespecified test](T17_protocol.md) · [Environment](environment.txt)

From this directory run:

```sh
./replay.sh
```

The replay checks the saved 54-case calibration, fit coefficients, allowed inputs and all 24 frozen forecasts against their hashes, then regenerates them in a fresh temporary directory. The scoring stage regenerates the complete first-click blocks, held-out errors, controls and reference calculation. Every saved CSV is compared with absolute tolerance 10⁻⁹ and relative tolerance 10⁻⁸. The raw-channel benchmark uses its prespecified 10⁻⁷ acceptance limit. Ordinary replay success includes reproducing the failed predictive hypothesis.

To reproduce the two stages independently:

```sh
python3 freeze.py --out /tmp/T17-fit
python3 score.py --lock-dir /tmp/T17-fit --out /tmp/T17-score
python3 figure.py --data /tmp/T17-score --out /tmp/T17-score/T17.svg
```

[design.py](design.py) specifies the disjoint route bank and ridge estimator. [marker.py](marker.py) implements the register-X sector propagation and separate local/B readers. [graph.py](graph.py) reuses the finite graph and bright-subspace decomposition from T16. [reference.py](reference.py) constructs a different basis and explicitly propagates the register-flipping Hamiltonian with a conventional evaluator time. [Held-out inputs](heldout_inputs.csv), [original forecasts](predictions.csv), [held-out results](outcomes.csv) and [scores](scores.csv) are separate tables. The preregistered criteria and operational interpretation are recorded in the report.
