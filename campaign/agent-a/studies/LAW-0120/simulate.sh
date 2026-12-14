#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for name in freeze extension cascade; do sha256sum -c "$name.sha256"; done
for name in stations history transfer collective cascade witnesses; do python "$name.py" > "$name.log"; done
python adversary.py >solver.log
z3 queries.smt2 >standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat expected.log)" = 24
test "$(grep -cx sat expected.log)" = 8
lean Storage.lean >lean.log
lean Collective.lean >collective-lean.log
lean Record.lean >record.log
test "$(cat lean.log collective-lean.log record.log | grep -c "^'")" = 27
if grep -E 'sorryAx|unknown|error:|warning:|timeout' lean.log collective-lean.log record.log solver.log standalone.log; then exit 1; fi
python figure.py
cat stations.log history.log collective.log transfer.log cascade.log solver.log
