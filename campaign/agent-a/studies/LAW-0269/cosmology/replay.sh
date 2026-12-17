#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256 rates.sha256
echo '0203d7eefcda7a60aaa410f4724207b630595ffd392156d433dcac76ee7ee8d0  spectrum.csv' | sha256sum --quiet -c -
for n in test calibrate thermal endpoints; do
    python -B "$n.py"|diff -u "$n.log" -
done
echo "Massive relics, pressure and transported likelihoods replayed"
