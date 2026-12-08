# T111 · Do two fixed material phases transfer to selected graph arrivals?

Run `bash replay.sh` from this directory with Python 3, NumPy, SciPy and Matplotlib. It regenerates [observations.csv](observations.csv) and [figure.svg](figure.svg). Read the [frozen protocol](protocol.md), [result](result.md) and [reference software](environment.txt).

counter.py and its fixture are unchanged from T99. meter.py checks the T102 calibration against the locked gaps, trigger parameters and port strength. replay.sh runs the four-bin primary and the later 80-bin T103-rule audit in resolved/.

The numerical tables contain 13 significant digits. The local graph growth and integer path lengths are deterministic. Cross-platform sparse evolution can differ near floating-point roundoff; compare integrated launch weights to 1e−9 absolute tolerance.

The half-bin audit preserves its original raw tables. It recomputes both tables into a temporary directory and checks schema, row order, identifiers, counts, eligibility, missing flags and each 0.01 decision exactly. Its numeric comparison allows 2×10⁻¹² absolute difference per scalar. Independently recomputed sparse propagation and conditioned small home masses can vary in their last printed digits. To produce fresh tables for inspection, run `python3 resolved/audit.py --output-dir /tmp/T111-fine-bins`. The four-bin primary replay is unchanged.
