#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256
python guards.py | diff -u guards.log -
python boundary.py | diff -u boundary.log -
echo 'Boundary spectrum and entropy audit reproduced'
