#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg LC_ALL=C
python3 short.py
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
cp device.py forecast.py run.py experiment.txt calibration.csv loop-counts.csv quadratures.csv wrap-counts.csv bank-scan.csv "$stage"/
(cd "$stage" && python3 run.py predict)
cp "$stage"/{fit.csv,predictions.csv,sensitivity.csv,short-predictions.csv} .
python3 run.py held
python3 prove.py
