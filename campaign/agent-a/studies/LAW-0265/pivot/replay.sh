#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python bound.py | diff -u bound.log -
python run.py | diff -u run.log -
echo 'Shifted pivot and envelope checks passed'
