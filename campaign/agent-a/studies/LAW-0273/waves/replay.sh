#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c design.sha256 inputs.sha256
for n in algebra scans bridge phases;do python -B "$n.py" |diff -u "$n.log" -;done
echo 'Finite-box dispersion and phase tests passed'
