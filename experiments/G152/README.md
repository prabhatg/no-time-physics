# Reproduce G152

Run `bash replay.sh` from this directory with the Python packages in [environment.txt](environment.txt). The deterministic program regenerates [observations.csv](observations.csv) and [figure.svg](figure.svg), then checks the numerical bounds in the [preregistered protocol](protocol.md). Floating-point residuals can differ in the last digits across platforms. No downloads, random draws or fitting are required.

The [fixture](inputs/fixture.json) freezes the T80 return fraction and material/weak constants. [run.py](run.py) contains this instrument and its comparison. [readout.py](readout.py) handles the tabulation, plot and local readout helpers. [Scientific result and limitations](result.md).
