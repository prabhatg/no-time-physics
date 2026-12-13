#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for name in freeze extension direction; do sha256sum -c "$name.sha256"; done
for name in experiment controls momentum audit; do python "$name.py" > "$name.log"; done
python adversary.py >solver.log
z3 queries.smt2 >standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat expected.log)" = 25
test "$(grep -cx sat expected.log)" = 7
lean Paths.lean >paths.log
lean Transfer.lean >transfer.log
test "$(cat paths.log transfer.log | grep -c "^'")" = 21
if grep -E 'sorryAx|unknown|error:|warning:|timeout' paths.log transfer.log solver.log standalone.log; then exit 1; fi
python figure.py
cat experiment.log controls.log momentum.log audit.log solver.log
