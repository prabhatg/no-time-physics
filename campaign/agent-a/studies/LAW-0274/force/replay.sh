#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256
for run in score cross raw; do
    python "$run.py" | diff -u "$run.log" -
done
echo "Force profile, HUST and CP tests reproduced"
