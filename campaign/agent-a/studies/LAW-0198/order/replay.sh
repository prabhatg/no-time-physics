#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c freeze.sha256 weighted.sha256 information.sha256 inputs.sha256
lean Detector.lean |diff -u lean.log -
python guards.py |diff -u guards.log -
python ruler.py |diff -u ruler.log -
python echo.py
python meter.py |diff -u meter.log -
python cost.py |diff -u cost.log -
t=$(mktemp)
trap 'rm -f "$t"' EXIT
python battery.py "$t" |diff -u battery.log -
python verify.py "$t"
echo 'Verified detector, echoes, information and battery costs'
