#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 attack.sha256 bridge.sha256
lean Phase.lean | diff -u lean.log -
python formal.py | diff -u formal.log -
python model.py | diff -u model.log -
python trials.py | diff -u trials.csv -
python roll.py | diff -u roll.log -
python heat.py | diff -u heat.csv -
python temperature.py | diff -u heat.log -
python challenge.py | diff -u challenge.log -
python bridge.py | diff -u bridge.log -
python transfer.py | diff -u transfer.log -
echo "Verified decay clocks, translated arm, finite switching, thermal budgets, hazard rival and old panels"
