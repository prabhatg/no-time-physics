#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
sha256sum -c freeze.sha256 B.sha256
for f in d[12]_*.py; do
  name="${f%.py}"
  python3 -I "$f" > "$name.log"
  diff -u "$name.txt" "$name.log"
done
for name in surface lattice action observer solver; do python "$name.py" > "$name.log"; done
z3 queries.smt2 > standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat standalone.log)" = 53
test "$(grep -cx sat standalone.log)" = 12
for f in Projection Records; do lean "$f.lean" > "$f.log"; done
test "$(cat Projection.log Records.log | grep -c "^'")" = 46
if grep -Ei 'unknown|sorryAx|warning:|error:|timeout' Projection.log Records.log solver.log standalone.log; then exit 1; fi
python chart.py
cat d[12]_*.log surface.log lattice.log action.log observer.log solver.log Projection.log Records.log
