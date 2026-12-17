#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
python shares.py |diff -u shares.log -
echo 'Verified two matter assignments, share sensitivity and normalized conditional evidence'
