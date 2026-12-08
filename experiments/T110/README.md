# T110 · The unchanged finite trigger reads a held irregular graph

Run `bash replay.sh` from this directory with Python 3, NumPy, SciPy and Matplotlib. It regenerates [observations.csv](observations.csv) and [figure.svg](figure.svg). Read the [frozen protocol](protocol.md), [result](result.md) and [reference software](environment.txt).

counter.py and its fixture were copied byte-for-byte from T99. The code checks the transferred parameters against the separate T102 frozen case file before numerical evaluation. Inspect path_weights.csv to audit every final path weight.

The numerical tables contain 13 significant digits. The local graph growth and integer path lengths are deterministic. Cross-platform sparse evolution can differ near floating-point roundoff; compare integrated launch weights to 1e−9 absolute tolerance.
