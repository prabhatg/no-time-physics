#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c locked.sha256 extension.sha256 preparation.sha256 rival.sha256 weak.sha256
for f in membrane cavity prepare audit tail relic transport weak; do
    echo "Checking $f"
    python "$f.py" > "$f.log"
done
lean Wall.lean > lean.log
test "$(grep -c '^.Wall\.' lean.log)" = 12
if grep -q 'sorryAx' lean.log; then exit 1; fi
z3 checks.smt2 > solver.log
test "$(grep -cx unsat solver.log)" = 10
test "$(grep -cx sat solver.log)" = 3
if grep -E 'unknown|error' solver.log; then exit 1; fi
python figure.py
