#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256 projection.sha256 density.sha256
for t in gas probe guards density;do
    python -B "$t.py" | diff -u "$t.log" -
done
echo 'Common-speed rival, finite bath and probe reproduced'
