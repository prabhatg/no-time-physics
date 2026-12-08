# G155 · Spatial separation from interval overlap

From this directory run `bash replay.sh` with Python 3, NumPy, SciPy and Matplotlib. The program recreates [observations.csv](observations.csv) and [figure.svg](figure.svg). The complete per-diamond ensemble is in [samples.csv](samples.csv). See [the pre-scoring protocol](protocol.md) and [result](result.md) for the calibration, physical assumptions and held-out verdict.

The reader pools count totals across the registered 48 replicates, exactly as frozen. The zero-overlap flag marks saturation. The numerical inversion uses the supplied history; the flat reader uses the bare counts.

Reference versions are listed in [environment.txt](environment.txt). Rounded tabular output uses 13 significant digits. For a cross-platform replay, allow numerical drift of 1e−7 in T90’s differenced drift and 1e−9 in the smooth deterministic geometrical observables. Stochastic replay uses NumPy PCG64 and the archived reference versions.
