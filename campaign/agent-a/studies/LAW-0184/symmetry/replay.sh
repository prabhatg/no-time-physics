#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 race.sha256
lean Orbit.lean |diff -u Orbit.log -
if grep -nE 'sorry|admit|^axiom ' Orbit.lean Orbit.log; then exit 1;fi
for p in guards audit race;do python -B "$p.py" |diff -u "$p.log" -;done
echo 'Verified box symmetry audit'
