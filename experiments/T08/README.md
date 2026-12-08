# Replay T08

Read [the fixed-pair protocol](T08_protocol.md) before the [experiment report](T08_result.md). [routes.csv](routes.csv) holds the pure route settings and the absorbing-port reference readings copied from T07. The replay keeps the chosen pair fixed.

From the experiment directory, with the versions in [environment.txt](environment.txt):

```sh
sha256sum -c protocol.sha256
python run.py --out /tmp/no-time-T08
```

The command regenerates [readings.csv](readings.csv), [matrices.csv](matrices.csv), [differences.csv](differences.csv), [controls.csv](controls.csv), and [receiver.svg](receiver.svg). The matrix entries are unconditional on collection. Each row and column is one of S, A, B. The phase and population columns in readings.csv are conditional on detecting the particle in the chain. differences.csv uses R1 minus R2, in the route order of routes.csv. Controls check normalization, matrix positivity, a blank positive-acceptance and null-probe control, a detached null receiver and an independent sparse reversibility benchmark. Finite-gate transfer failures are recorded in differences.csv and do not signal a replay error.

## Verified archive replay

From the repository root or the root of the extracted archive, run the command below. The replay verifies every reference checksum and reruns the experiment in a temporary directory. CSV comparisons use 10⁻⁹ absolute and relative tolerance and compare labels and row order. Plot bytes can vary with the plotting environment.

```sh
bash experiments/T08/replay.sh
```
