#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256 extension.sha256
for script in exact witness sample;do
    python -B "$script.py" | diff -u "$script.log" -
done
echo 'Trace signs, matched spectra, count comparisons and kinetic rival passed'
