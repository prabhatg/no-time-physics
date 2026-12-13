#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
sha256sum -c freeze.sha256
sha256sum -c AgentB.sha256
review() {
  for f in [efgh][123]_*.py; do
    n=$(basename "$f" .py)
    python3 -I "$f" >"$n.log"
    if diff -u -L "$n.out" -L "$n.log" "$n.out" "$n.log" >"$n.diff"; then
      echo MATCH >"$n.diff"
    else
      test "$n" = f1_phase_memory_moduli
    fi
  done
}
review & reviewer=$!
python heat.py >heat.log & field=$!
python profile.py >profile.log & profile=$!
for n in color tensor masters modes solver; do python "$n.py" >"$n.log"; done
z3 queries.smt2 > standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat standalone.log)" = 37
test "$(grep -cx sat standalone.log)" = 7
for n in Matching Modes; do lean "$n.lean" > "$n.log"; done
test "$(cat Matching.log Modes.log | grep -c "^'")" = 33
if grep -Ei 'unknown$|sorryAx|warning:|error:|timeout' Matching.log Modes.log solver.log standalone.log; then exit 1; fi
python chart.py
wait "$reviewer"
wait "$field"
wait "$profile"
cat [efgh][123]_*.diff color.log tensor.log masters.log heat.log profile.log modes.log solver.log Matching.log Modes.log
