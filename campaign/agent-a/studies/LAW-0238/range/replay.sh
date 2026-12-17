#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 extra.sha256
for f in torque layers; do
    python "$f.py" | diff -u "$f.log" -
done
echo 'Verified 95 torque rows, conditional two-range responses, planar contrast and rivals'
