#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum -c freeze.sha256
for name in lead monitor direct calibration dark attacks; do python "$name.py" > "$name.log"; done
python adversary.py >solver.log
z3 queries.smt2 >standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat expected.log)" = 29
test "$(grep -cx sat expected.log)" = 7
lean Gate.lean >gate.log
lean Tags.lean >tags.log
test "$(cat gate.log tags.log | grep -c "^'")" = 25
if grep -E 'sorryAx|unknown|error:|warning:|timeout' gate.log tags.log solver.log standalone.log; then exit 1; fi
python figure.py
cat lead.log monitor.log direct.log calibration.log dark.log attacks.log solver.log
