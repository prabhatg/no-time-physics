#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256
python -B ledger.py |diff -u ledger.log -
python -B plane.py |diff -u plane.log -
echo 'Generator and vacuum comparison reproduced'
