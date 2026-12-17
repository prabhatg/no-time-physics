#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 extension.sha256 supply.sha256
lean Counter.lean | diff -u lean.log -
python proof.py | diff -u proof.log -
python counter.py | diff -u readings.csv -
python phase.py | diff -u phase.csv -
python summarize.py | diff -u summary.log -
python ideal.py | diff -u ideal.log -
python supply.py | diff -u supply.log -
echo "Verified masked receivers, saturation, finite pump, phase and matched calibration rivals"
