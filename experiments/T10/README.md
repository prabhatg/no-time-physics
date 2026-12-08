# T10 reproducibility

Regenerate the outputs from this directory with `OPENBLAS_NUM_THREADS=1 python run.py --out /tmp/T10-output`. The reference environment is in [environment.txt](environment.txt). The [protocol](T10_protocol.md) fixed the routes and tests before scoring; the [report](T10_result.md) interprets the result. No random inputs or prior checkpoint files are required.

- `calibration.csv` stores the isolated probe readings, recovered slopes and a second calibration check.
- `benchmark.csv` stores spatial-only first-order predictions, the unprobed delivery probability, local occupation and survivor correction. A/B exposures and the gate are in units of ℏ/J.
- `readings.csv` covers all held-out geometries, controls, gates and exchange strengths. X=2 Re ρ[j,S] and Q=−2 Im ρ[j,S]. Populations and quadratures are conditional on delivery. T_A and T_B are Q divided by each separately calibrated rest slope.
- `density.csv` gives all real and imaginary entries of the unnormalized collected matrix. Indices 0,1,2 mean S,A,B, respectively. Delivered probability is its trace.
- `checks.csv` records all 22 predeclared tests and individual tolerances. `refinement.csv` records the primary benchmark and direct calculation at three integration step counts.
- `T10_weak_response.svg` plots finite-strength readings and their weak limits. The companion data tables provide numerical values.

## Verified archive replay

From the repository root or the root of the extracted archive, run the command below. The replay verifies every reference checksum and reruns the experiment in a temporary directory. CSV comparisons use 10⁻⁹ absolute and relative tolerance and compare labels and row order. Plot bytes can vary with the plotting environment.

```sh
bash experiments/T10/replay.sh
```
