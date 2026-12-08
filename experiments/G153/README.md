# G153 · Angular distance over a hidden expansion history

From this directory run `bash replay.sh` with Python 3, NumPy, SciPy and Matplotlib. The program recreates [observations.csv](observations.csv) and [figure.svg](figure.svg). See [the pre-scoring protocol](protocol.md) and [result](result.md) for the calibration, physical assumptions and held-out verdict.

DOP853 radial integration generates the angular reading and 48-node Gauss–Legendre quadrature forecasts the distance. The table reproduces the numeric input labels and both rod lengths.

Reference versions are listed in [environment.txt](environment.txt). Rounded tabular output uses 13 significant digits. For a cross-platform replay, allow numerical drift of 1e−7 in T90’s differenced drift and 1e−9 in the smooth deterministic geometrical observables. Stochastic replay uses NumPy PCG64 and the archived reference versions.
