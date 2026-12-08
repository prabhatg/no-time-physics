# Reproduce T99

Run `bash replay.sh` with the [reference packages](environment.txt). This regenerates all deterministic [primary measurements](observations.csv) and the [figure](figure.svg) and evaluates the pre-scoring acceptance rules. The [protocol](protocol.md), [input parameters](inputs/fixture.json), [counter model](counter.py), [instrument](run.py) and [result](result.md) are self-contained. The per-start denominator is one newly prepared counter. The per-launch denominator includes the T84 mechanical gate. Numerical comparisons use the tolerances in the protocol.

The independent muon-lifetime supplement has its own frozen protocol and [replay instructions](muon-benchmark/README.md).
