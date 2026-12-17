#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256 release.sha256
for name in limit score released;do
    python -B "$name.py" | diff -u "$name.log" -
done
echo 'Expansion floor, sudden rival and released spectra checks passed'
