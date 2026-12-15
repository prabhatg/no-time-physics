#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256
for study in measure extra wilson guards; do
    python "$study.py" | diff -u "$study.log" -
done
echo 'Verified meters'
