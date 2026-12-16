#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 follow.sha256
lean Thermal.lean |diff -u lean.log -
python formal.py |diff -u formal.log -
python panel.py |diff -u panel.csv -
python risk.py |diff -u risk.log -
python challenge.py |diff -u challenge.log -
echo 'Verified arbitrary switches, aperture compensation, finite calibration and all 21 thermal challenges'
