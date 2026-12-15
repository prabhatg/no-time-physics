#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONPATH=.. PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256
lean Refinement.lean | diff -u Refinement.log -
for script in checks vertices exact tensor source curvature; do
    python -B "$script.py" | diff -u "$script.log" -
done
echo "Gravity replay passed"
