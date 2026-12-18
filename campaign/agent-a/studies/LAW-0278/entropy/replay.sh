#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c frozen.sha256 cutoff.sha256
python collapse.py |diff -u check.log -
python cutoff.py |diff -u cutoff.log -
echo 'Vacuum-dependent collapse and first-light interval checks passed'
