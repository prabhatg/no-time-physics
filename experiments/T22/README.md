# Replay T22

[Experiment report](T22_result.md) · [Prespecified protocol](T22_protocol.md) · [Numerical environment](environment.txt)

From this directory run:

```sh
./replay.sh
```

The replay verifies the original protocol, calibration and forecast hashes, reconstructs isolated contact and junction calibrations, and regenerates the full held-out scattering predictions. It then runs the independent end-to-end Hamiltonian solution, the additional exact rational loop and walk checks, and the figure. It compares every saved CSV, allowing absolute and relative tolerance 10⁻¹⁰ for ordinary numeric fields. Exact fraction strings are compared literally. A clean replay uses a temporary output directory.

For separate calibration/forecast and scoring stages:

```sh
python3 forecast.py --out /tmp/T22-forecast
python3 score.py --lock-dir /tmp/T22-forecast --out /tmp/T22-score
python3 exact_loop.py --out /tmp/T22-score
python3 figure.py --data /tmp/T22-score --out /tmp/T22-score/T22.svg
```

[data.py](data.py) sets the two energies, bank of disjoint calibration and application specimens, sign convention and serialization. [forecast.py](forecast.py) calibrates a multiport star by phase-sensitive measurements at two sites of every leg. Its port equations include all returns. The simple-path comparator uses the same measured port data. [reference.py](reference.py) independently assembles the full site Hamiltonian with two outgoing leads. [score.py](score.py) checks all 36 complex scattering entries per mode and graph as well as all source-only raw material matrices, both transmitted quadratures, positive response and flux closure. [exact_loop.py](exact_loop.py) evaluates one loop over Gaussian rationals. [Results](scored.csv) and [all checks](checks.csv) include all frozen controls.
