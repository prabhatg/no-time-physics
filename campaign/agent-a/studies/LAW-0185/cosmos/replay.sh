#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 stochastic.sha256
lean Count.lean |diff -u Count.log -
for s in analysis certify guards randomwalk rival;do python3 -B "$s.py" | diff -u "$s.log" -;done
echo 'Verified LAW-0185 DESI DR2 expansion challenge'
