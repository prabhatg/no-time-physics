# G175 · Two growth histories share a final graph and finite-clock record

Run `bash replay.sh` from this directory with Python 3, NumPy, SciPy and Matplotlib. It regenerates [observations.csv](observations.csv) and [figure.svg](figure.svg). Read the [frozen protocol](protocol.md), [result](result.md) and [reference software](environment.txt).

The unchanged T99 counter and the T102 parameter comparison are replayed as part of the physics calculation. The Z3 arithmetic proof requires libz3. If Lean is on PATH, the script also checks Stem.lean; the reference kernel was Lean 4.19.0.

The numerical tables contain 13 significant digits. The local graph growth and integer path lengths are deterministic. Cross-platform sparse evolution can differ near floating-point roundoff; compare integrated launch weights to 1e−9 absolute tolerance.
