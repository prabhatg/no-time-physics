#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c design.sha256 extra.sha256
python -B soft.py | diff -u soft.log -
python -B flow.py | diff -u flow.log -
echo 'Matched scalar partner and gauge-flow checks passed'
