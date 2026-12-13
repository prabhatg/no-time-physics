#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
sha256sum -c freeze.sha256 B.sha256
python warp.py >warp.log
for f in c[1-7]*_*.py; do
  name="${f%.py}"
  python3 -I "$f" > "$name.log"
  if [[ "$name" == c4_clocks ]]; then
    diff -ub <(sed 's/-0\.00000000/0.00000000/g' "$name.txt") <(sed 's/-0\.00000000/0.00000000/g' "$name.log")
  else
    diff -u "$name.txt" "$name.log"
  fi
done
for name in annulus mixed records solver; do python "$name.py" > "$name.log"; done
z3 queries.smt2 > standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat standalone.log)" = 53
test "$(grep -cx sat standalone.log)" = 10
for f in Geometry Threshold; do lean "$f.lean" > "$f.log"; done
test "$(cat Geometry.log Threshold.log | grep -c "^'")" = 43
if grep -Ei 'unknown|sorryAx|warning:|error:|timeout' Geometry.log Threshold.log solver.log standalone.log; then exit 1; fi
python chart.py
cat warp.log c[1-7]*.log annulus.log mixed.log records.log solver.log Geometry.log Threshold.log
