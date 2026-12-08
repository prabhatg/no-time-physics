# G165 · Growth dimension and a diffusion clock

From this directory run `bash replay.sh` with Python 3, NumPy, SciPy and Matplotlib. It regenerates [observations.csv](observations.csv) and [figure.svg](figure.svg). Numerical tables use 13 significant digits. Deterministic graph counts compare exactly; allow 1e−9 absolute error in the sparse scalar and phase comparisons. [Experiment result](result.md) · [Pre-scoring protocol](protocol.md) · [Environment](environment.txt)

The sparse walk and scalar systems are solved independently. Full replay also requires libz3 (reference 4.13.3.0). If Lean is on PATH, the script checks the multiplicative identity; the reference proof passed with Lean 4.19.0.
