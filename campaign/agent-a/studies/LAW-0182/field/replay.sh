#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum -c freeze.sha256
lean Bounds.lean | diff -u lean.log -
for name in guards ring four; do
    python3 -B "$name.py" | diff -u "$name.log" -
done
echo "Strong field reduction reproduced"
