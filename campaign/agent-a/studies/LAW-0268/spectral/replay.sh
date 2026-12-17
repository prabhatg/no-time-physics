#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 LC_ALL=C
sha256sum --quiet -c *.sha256
for i in measure cross; do
    python -B "$i.py" |diff -u "$i.log" -
done
echo 'Covariant reservoir, spectral moments and finite dust checks passed'
