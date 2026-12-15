#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256 normalization.sha256 rival.sha256
for trial in thermal probes rival; do
    python -B "$trial.py" | diff -u "$trial.log" -
done
echo 'Thermal and resonant-probe audit reproduced'
