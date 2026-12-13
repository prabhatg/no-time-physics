#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for f in freeze extension pair; do sha256sum -c "$f.sha256"; done
for f in experiment refined transfer two; do python "$f.py" >"$f.log"; done
python sharpen.py
python audit.py > audit.log
python relations.py > solver.log
lean Contacts.lean > lean.log
lean Relations.lean > relations.log
test "$(grep -c "^'Contacts" lean.log)" = 15
test "$(grep -c "^'Relations" relations.log)" = 7
test "$(grep -c ' unsat$' solver.log)" = 27
test "$(grep -c ' sat$' solver.log)" = 6
if grep -E 'sorryAx|error:|warning:|unknown|timeout' lean.log relations.log solver.log; then exit 1; fi
python figure.py
cat experiment.log refined.log transfer.log two.log audit.log solver.log
