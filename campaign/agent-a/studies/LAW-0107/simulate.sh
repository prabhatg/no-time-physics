#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c designs.sha256
python universe.py >universe.log & g=$!
python mechanics.py >mechanics.log
python resonance.py >resonance.log
python records.py >records.log & r=$!
python probe.py >probe.log
python stiffen.py >stiffen.log
python dual.py >dual.log
python bandwidth.py >bandwidth.log
wait "$r"
wait "$g"
python audit.py >audit.log
lean Return.lean >lean.log
test "$(grep -c "^'ReturnStudy" lean.log)" = 18
if grep -E 'sorryAx|error:|warning:' lean.log; then exit 1; fi
z3 checks.smt2 >solver.log
test "$(grep -cx unsat solver.log)" = 12
test "$(grep -cx sat solver.log)" = 4
if grep -E 'unknown|error' solver.log; then exit 1; fi
python figure.py
cat audit.log
