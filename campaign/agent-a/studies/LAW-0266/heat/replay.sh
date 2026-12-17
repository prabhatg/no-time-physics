#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
sha256sum --quiet -c design.sha256
python -B bound.py |diff -u bound.log -
python -B test.py |diff -u test.log -
echo 'Independent final density and angular transfer checks passed'
