#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c locked.sha256 strength.sha256 interface.sha256 stress.sha256
for test in wave speed;do
    echo "Simulating $test"
    bash "$test.sh" 2>"$test.log"
done
for test in audit locality expand windows independent gradient interface outgoing protect plasma nuclei radiation stress coverage;do
    echo "Checking $test"
    python "$test.py" > "$test.log"
done
lean Gauge.lean >lean.log
test "$(grep -c '^.Gauge\.' lean.log)" = 18
if grep -q sorryAx lean.log;then exit 1;fi
z3 checks.smt2 >solver.log
z3 coverage.smt2 >>coverage.log
test "$(grep -cx unsat solver.log)" = 8
test "$(grep -cx sat solver.log)" = 5
test "$(grep -cx unsat coverage.log)" = 1
if grep -E '^unknown$|^[(]error' solver.log coverage.log;then exit 1;fi
python figure.py
