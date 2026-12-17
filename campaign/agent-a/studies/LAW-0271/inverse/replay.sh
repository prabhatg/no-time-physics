#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256 inputs.sha256
python -B controls.py |diff -u controls.log -
python -B pair.py |diff -u pair.log -
python -B balance.py |diff -u balance.log -
echo 'Weighted-count control, inverse and pair vertices verified'
