#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c frozen.sha256
bash spectral.sh
python readout.py > outgoing.log
sha256sum -c predictions.sha256
bash time.sh
python score.py > score.log
python gravity_predict.py
sha256sum -c gravity.sha256
python gravity_check.py > gravity.log
sha256sum -c reference.sha256
python reference.py > reference.log
python audit.py > audit.log
lean Closed.lean > lean.log
z3 closed.smt2 > solver.log
test "$(grep -cx sat solver.log)" = 2
test "$(grep -cx unsat solver.log)" = 9
