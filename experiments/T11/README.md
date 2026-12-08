# Reproduce T11

The frozen protocol gives the routes, material calibration, gates and numeric thresholds. The result interprets the raw ensembles. [Protocol](T11_protocol.md) · [Result](T11_result.md) · [Environment](environment.txt)

Run from this directory in a Python environment with NumPy, SciPy and Matplotlib.

```sh
sha256sum -c frozen_protocol.sha256
OPENBLAS_NUM_THREADS=1 python run.py --out /tmp/t11-output
python formal_check.py
```

The numerical replay writes six CSVs and an SVG. All inputs are deterministic. The solver supplement uses Z3 through its executable or native shared library and prints `unsat`. The scientific tests are tabulated in [checks.csv](checks.csv); each row includes its measured value and threshold.

| Data | Contents |
|---|---|
| [calibration.csv](calibration.csv) | Independent A and B exposures, fitted rates and validation |
| [readings.csv](readings.csv) | Deposited and trapped mass, population, quadratures, radius and unnormalized density entries |
| [single_duration.csv](single_duration.csv) | Duration from principal A phase and resulting complex-B prediction |
| [spinless_moments.csv](spinless_moments.csv) | Arrival-distribution predictions compared against two-level propagation |
| [arrival_bins.csv](arrival_bins.csv) | Raw mass and complex moment contribution per integration bin for both frequencies |
| [T11_clock_readings.svg](T11_clock_readings.svg) | Conditional Z and Q on the unit disk for all gates, materials and routes |

## Verified archive replay

From the repository root or the root of the extracted archive, run the command below. The replay verifies every reference checksum and reruns the experiment in a temporary directory. CSV comparisons use 10⁻⁹ absolute and relative tolerance and compare labels and row order. Plot bytes can vary with the plotting environment.

```sh
bash experiments/T11/replay.sh
```

Pass `--formal` for the additional algebra checks. T11 uses the Z3 executable or shared library.
