#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
sha256sum -c freeze.sha256
for name in observer counts cycles transfer solver; do python "$name.py" >"$name.log"; done
z3 queries.smt2 >standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat standalone.log)" = 63
test "$(grep -cx sat standalone.log)" = 8
for f in Exchange Records Cycle; do lean "$f.lean" >"$f.log"; done
test "$(cat Exchange.log Records.log Cycle.log | grep -c "^'")" = 38
if grep -Ei 'unknown|sorryAx|warning:|error:|timeout' Exchange.log Records.log Cycle.log solver.log standalone.log; then exit 1; fi
python chart.py
cat observer.log counts.log cycles.log transfer.log solver.log Exchange.log Records.log Cycle.log
