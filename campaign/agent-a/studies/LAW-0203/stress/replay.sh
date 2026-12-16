#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
lean Hidden.lean |diff -u lean.log -
python guard.py |diff -u guard.log -
python spectrum.py |diff -u spectrum.csv -
python tower.py |diff -u tower.csv -
python waves.py |diff -u waves.csv -
python spectral.py |diff -u spectral.csv -
echo 'Verified hidden curvature, tower moments, flux, shear and spectral signs'
