#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum -c freeze.sha256
lean Layer.lean | diff -u Layer.log -
for task in sheet contrast guards; do
    python3 -B "$task.py" | diff -u "$task.log" -
done
echo "Thermal checks passed"
