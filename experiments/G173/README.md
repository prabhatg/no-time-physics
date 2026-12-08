# G173 · A directed radar echo and a reversible graph rod

Run `bash replay.sh` from this directory with Python 3, NumPy, SciPy and Matplotlib. It regenerates [observations.csv](observations.csv) and [figure.svg](figure.svg). Read the [frozen protocol](protocol.md), [result](result.md) and [reference software](environment.txt).

Two port labels share the same mechanical boundary for this experiment. Frozen parameter files document the related counter/clock, which the independent range and rod do not query.

The numerical tables contain 13 significant digits. The local graph growth and integer path lengths are deterministic. Cross-platform sparse evolution can differ near floating-point roundoff; compare integrated launch weights to 1e−9 absolute tolerance.
