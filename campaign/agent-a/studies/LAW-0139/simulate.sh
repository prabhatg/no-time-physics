#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
sha256sum -c freeze.sha256
bash reviews.sh > review.log
cat review.log
for name in spectrum matching solver; do
  python "$name.py" > "$name.log"
  cat "$name.log"
done
z3 queries.smt2 > standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat standalone.log)" = 38
test "$(grep -cx sat standalone.log)" = 11
for f in Contacts Recoil; do lean "$f.lean" > "$f.log"; done
test "$(cat Contacts.log Recoil.log | grep -c "^'")" = 34
if grep -Ei 'unknown|sorryAx|warning:|error:|timeout' Contacts.log Recoil.log solver.log standalone.log; then exit 1; fi
cat Contacts.log Recoil.log
python chart.py
