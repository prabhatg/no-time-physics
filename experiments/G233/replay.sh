#!/usr/bin/env bash
set -eu
export LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")"
python3 calibrate.py
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
cp calibration.json design.json id.txt local_g.json forecast.py analytic.py common.py "$stage/"
(cd "$stage" && python3 forecast.py)
cp "$stage/predictions.csv" .
python3 evaluate.py
python3 score.py
