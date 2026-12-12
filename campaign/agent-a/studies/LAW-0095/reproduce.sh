#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c frozen.sha256
bash predict.sh
sha256sum -c forecasts.sha256
bash time_run.sh
python score.py > scores.log
python coupled.py > ports.json
sha256sum -c extension.sha256
python check_ports.py > matter.log
python audit.py > audit.log
lean Junction.lean
z3 junction.smt2 > solver.log
test "$(grep -cx sat solver.log)" = 2
test "$(grep -cx unsat solver.log)" = 9
