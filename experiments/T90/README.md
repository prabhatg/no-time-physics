# T90 · Null wavefronts and spectroscopic drift

From this directory run `bash replay.sh` with Python 3, NumPy, SciPy and Matplotlib. The program recreates [observations.csv](observations.csv) and [figure.svg](figure.svg). See [the pre-scoring protocol](protocol.md) and [result](result.md) for the calibration, physical assumptions and held-out verdict.

The wavefront solver uses SciPy quadrature and Brent roots. The full replay additionally requires libz3 (reference 4.13.3.0). If Lean is on PATH it also runs the checked endpoint algebra with `lean Endpoint.lean`. Lean 4.19.0 was used for the reference proof.

Reference versions are listed in [environment.txt](environment.txt). Rounded tabular output uses 13 significant digits. For a cross-platform replay, allow numerical drift of 1e−7 in T90’s differenced drift and 1e−9 in the smooth deterministic geometrical observables. Stochastic replay uses NumPy PCG64 and the archived reference versions.
