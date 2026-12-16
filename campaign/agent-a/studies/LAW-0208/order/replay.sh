#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 audit.sha256 review.sha256
lean Return.lean |diff -u lean.log -
python check.py |diff -u check.log -
python spectrum.py |diff -u spectrum.csv -
python panel.py |diff -u panel.csv -
python score.py |diff -u score.log -
for stage in aging moments cross roots; do
    python "$stage.py" |diff -u "$stage.log" -
done
python thermal.py |diff -u thermal.csv -
python bath.py |diff -u bath.log -
python enclose.py |diff -u enclose.log -
echo "Verified spectral preparation, overlap readout, temperature bounds, aging and boost crossover"
