# T100 · Confluence and transfer of two order clocks

From this directory run `bash replay.sh` with Python 3, NumPy, SciPy and Matplotlib. It regenerates [observations.csv](observations.csv) and [figure.svg](figure.svg). Numerical tables use 13 significant digits. Deterministic graph counts compare exactly; allow 1e−9 absolute error in the sparse scalar and phase comparisons. [Experiment result](result.md) · [Pre-scoring protocol](protocol.md) · [Environment](environment.txt)

The graph hash includes each generated leaf bond and its lineage-labeled source and sink. Each scheduler order receives the same input grammar. Only the scheduler seed varies.
