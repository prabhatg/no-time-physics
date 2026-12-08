# T91 · Two clocks on one causal diamond

From this directory run `bash replay.sh` with Python 3, NumPy, SciPy and Matplotlib. The program recreates [observations.csv](observations.csv) and [figure.svg](figure.svg). The complete per-diamond ensemble is in [samples.csv](samples.csv). See [the pre-scoring protocol](protocol.md) and [result](result.md) for the calibration, physical assumptions and held-out verdict.

The seed, calibration/evaluation split, density, case and individual records are persisted. The figure shows 1.96 standard errors including uncertainty in the common flat calibration. Reading H_bound and N_bound gives the prespecified point-estimate criterion.

Reference versions are listed in [environment.txt](environment.txt). Rounded tabular output uses 13 significant digits. For a cross-platform replay, allow numerical drift of 1e−7 in T90’s differenced drift and 1e−9 in the smooth deterministic geometrical observables. Stochastic replay uses NumPy PCG64 and the archived reference versions.
