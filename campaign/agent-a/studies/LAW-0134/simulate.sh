#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
sha256sum -c freeze.sha256 extension.sha256 B.sha256
for name in B_law132 B_cones; do
  python3 -I "$name.py" >"$name.log"
  diff -u "$name.txt" "$name.log"
done
python3 -I audit.py >audit.log
for name in symbol clocks exchange response solver; do python "$name.py" >"$name.log"; done
z3 queries.smt2 > standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat standalone.log)" = 56
test "$(grep -cx sat standalone.log)" = 9
for f in Metric Readout Transfer; do lean "$f.lean" >"$f.log"; done
test "$(cat Metric.log Readout.log Transfer.log | grep -c "^'")" = 42
if grep -Ei 'unknown|sorryAx|warning:|error:|timeout' Metric.log Readout.log Transfer.log solver.log standalone.log; then exit 1; fi
python chart.py
cat audit.log B_law132.log B_cones.log symbol.log clocks.log exchange.log response.log solver.log Metric.log Readout.log Transfer.log
