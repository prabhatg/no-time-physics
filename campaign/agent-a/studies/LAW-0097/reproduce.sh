#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256
bash simulate.sh 20
python forecast.py > forecast.log
sha256sum -c lock.sha256
bash simulate.sh 40 80
python evaluate.py > scores.log
sha256sum -c extension.sha256
sha256sum -c amended.sha256
bash amended.sh
sha256sum -c grids.sha256
python screen.py > screen.log
python audit.py > audit.log
lean Unification.lean > lean.log
! grep -q sorryAx lean.log
z3 geometry.smt2 > solver.log
test "$(grep -cx sat solver.log)" = 4
test "$(grep -cx unsat solver.log)" = 9
