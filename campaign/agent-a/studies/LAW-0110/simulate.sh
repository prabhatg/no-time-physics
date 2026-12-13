#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for name in freeze challenge support bath witness gravity; do sha256sum -c "$name.sha256"; done
lean Messenger.lean >lean.log
test "$(grep -c "^'" lean.log)" = 22
if grep -E 'sorryAx|error:|warning:' lean.log; then exit 1; fi
z3 checks.smt2 >solver.log
test "$(grep -cx unsat solver.log)" = 9
test "$(grep -cx sat solver.log)" = 4
if grep -E 'unknown|error' solver.log; then exit 1; fi
python gravity.py >gravity.log & grav=$!
python wave.py >wave.log & wave=$!
python field.py >field.log & fld=$!
python follow.py >follow.log & fol=$!
python mobile.py & mob=$!
python bath.py
python witness.py >witness.log
wait "$grav"
wait "$wave"
wait "$fld"
wait "$fol"
wait "$mob"
python audit.py >audit.log
python plot.py
cat audit.log gravity.log
