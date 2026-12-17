#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c quadrature.sha256
python banks.py | diff -u banks.log -
lean Flow.lean | diff -u lean.log -
python orders.py | diff -u orders.log -
python guard.py | diff -u guards.log -
python independent.py | diff -u independent.log -
echo 'Verified stable graph restriction, eight causal leaks and twenty-four charge defects.'
