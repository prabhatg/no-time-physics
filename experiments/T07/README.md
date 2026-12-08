# Replay T07

From this directory, verify the frozen design with `sha256sum -c protocol.sha256`. Run `bash replay.sh` to reproduce the scored evidence. For a fresh computational run, use:

```sh
OPENBLAS_NUM_THREADS=1 python run.py --out /tmp/T07-results
```

The script generates the two independent calibrations, all A-only selector observations, locked settings, both routes' complete deposited states and control scores. Its output does not depend on earlier experiment directories. The resting-pulse benchmark uses externally labeled durations in ℏ/J. The separate port-flux check uses timed quantum propagation of the same generator. The plot represents signed dimensionless ensemble quadratures; the observations and marker labels are also in selected.csv. See [the report](T07_result.md) and [the protocol](T07_protocol.md).


The [exact crossing certificate](certificate/README.md) supplies a second replay for the continuous result. Its [outward-rounded bounds](certificate/bounds.csv) enclose B on both intervals throughout which A crosses +1/5 in the complete-collection model.

## Verified archive replay

From the repository root or the root of the extracted archive, run the command below. The replay verifies every reference checksum and reruns the experiment in a temporary directory. CSV comparisons use 10⁻⁹ absolute and relative tolerance and compare labels and row order. Plot bytes can vary with the plotting environment.

```sh
bash experiments/T07/replay.sh
```
