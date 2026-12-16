#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 allocation.sha256
lean Readout.lean | diff -u lean.log -
for k in ruler tolman bath masks allocation sensor hidden adaptive guards;do
  python "$k.py" | diff -u "$k.log" -
done
echo 'Verified common-reference sensor, adaptive spectral bounds, disjoint geometry and thermal allocations'
