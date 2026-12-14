#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256
sha256sum -c challenge.sha256
lean Clock.lean > lean.log
test "$(grep -c "^'Clock" lean.log)" = 17
if grep -E 'sorryAx|error:|warning:' lean.log; then exit 1; fi
z3 checks.smt2 > solver.log
test "$(grep -cx unsat solver.log)" = 6
test "$(grep -cx sat solver.log)" = 4
if grep -E 'unknown|error' solver.log; then exit 1; fi
python guide.py > guide.log
python receiver.py > receiver.log
python score.py > score.log
cmp initial.log score.log
python audit.py > audit.log
python echo.py
python figure.py
gzip -nf sectors.csv
cat audit.log
