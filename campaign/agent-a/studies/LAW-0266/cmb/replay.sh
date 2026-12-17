#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c design.sha256
python -B response.py | diff -u response.log -
python -B yieldcheck.py | diff -u yield.log -
echo 'Squeezed transfer, running and angular entropy tests passed'
