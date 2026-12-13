#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
sha256sum -c freeze.sha256
for name in field memory transfer rotation moduli observer router solver; do
  python "$name.py" > "$name.log"
  cat "$name.log"
done
z3 queries.smt2 > standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat standalone.log)" = 51
test "$(grep -cx sat standalone.log)" = 13
for f in Channels Memory; do lean "$f.lean" > "$f.log"; done
test "$(cat Channels.log Memory.log | grep -c "^'")" = 38
if grep -Ei 'unknown|sorryAx|warning:|error:|timeout' Channels.log Memory.log solver.log standalone.log; then exit 1; fi
cat Channels.log Memory.log
python chart.py
