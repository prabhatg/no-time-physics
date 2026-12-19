#!/usr/bin/env bash
# Run inside a fresh input-only directory. No use of archived outputs.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for f in certify spectra drive bridge flux release motion steps doubling cost edges;do
 python "$f.py" >"$f.log"
done
python figure.py >witness.svg
