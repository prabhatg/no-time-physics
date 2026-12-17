#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256
python -B bound.py |diff -u bound.log -
python -B audit.py |diff -u audit.log -
echo 'Vacuum bounds, zero-point and heat ladder reproduced'
