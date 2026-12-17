#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c design.sha256
for x in gaps charges freeze; do python -B "$x.py"|diff -u "$x.log" -; done
echo 'Doublet gaps, charges, conditional coannihilation and controls passed'
