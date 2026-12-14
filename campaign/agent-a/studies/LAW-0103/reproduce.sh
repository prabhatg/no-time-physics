#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c locked.sha256 extension.sha256 thermal.sha256 clocks.sha256
for f in build pin clocks; do
    echo "Running $f"
    if test "$f" = clocks; then out=clock_build; else out=$f; fi
    bash "$f.sh" 2>"$out.log"
done
python extract.py
for f in rank atlas audit clocks shells constraints flavor nuclei radiation; do
    echo "Checking $f"
    python "$f.py" > "$f.log"
done
lean Action.lean > lean.log
test "$(grep -c '^.Action\.' lean.log)" = 14
if grep -q sorryAx lean.log; then exit 1; fi
z3 checks.smt2 > solver.log
test "$(grep -cx unsat solver.log)" = 8
test "$(grep -cx sat solver.log)" = 4
if grep -E '^unknown$|^[(]error' solver.log; then exit 1; fi
python figure.py
