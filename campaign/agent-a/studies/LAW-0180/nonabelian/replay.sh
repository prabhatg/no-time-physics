#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256
python color.py |diff -u color.log -
python signs.py |diff -u signs.log -
echo 'Color current, covariance and adjoint probes reproduced'
