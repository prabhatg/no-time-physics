#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for stage in freeze pulse envelope lapse validation; do sha256sum -c "$stage.sha256"; done
lean Readout.lean >lean.log
test "$(grep -c "^'" lean.log)" = 12
if grep -E 'sorryAx|warning:|error:' lean.log; then exit 1; fi
z3 checks.smt2 >solver.log
test "$(grep -cx unsat solver.log)" = 6
test "$(grep -cx sat solver.log)" = 3
if grep -E 'unknown|error' solver.log; then exit 1; fi
python strip.py >strip.log
python flips.py >flips.log & pid=$!
python model.py >model.log
python radial.py >radial.log
wait "$pid"
for step in pulse envelope window controls audit; do python "$step.py" >"$step.log"; done
python plot.py
cat audit.log
