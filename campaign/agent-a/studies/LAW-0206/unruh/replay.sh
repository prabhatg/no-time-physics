#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c --quiet freeze.sha256
lean Balance.lean | diff -u lean.log -
python checks.py | diff -u checks.log -
python therm.py | diff -u data.csv -
python summary.py | diff -u summary.log -
echo "Verified all old masks, pooled and local detailed balance, calibrated center and finite occupation budgets"
