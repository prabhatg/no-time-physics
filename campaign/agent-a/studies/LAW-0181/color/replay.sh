#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256 binding.sha256
python kernel.py |diff -u kernel.log -
python motion.py |diff -u motion.log -
python support.py |diff -u support.log -
echo 'Color face determinant, support and Haar checks passed'
