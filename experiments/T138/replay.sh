#!/usr/bin/env bash
set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
cd "$(dirname "$0")"
python3 calibrate.py
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
cp id.txt calibration.json design.json forecast.py instruments.py population.py arrivals.py io45.py "$stage/"
(cd "$stage" && python3 forecast.py)
cp "$stage/predictions.csv" .
python3 evaluate.py
python3 score.py
