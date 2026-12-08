#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python3 calibrate.py
forecast_dir=$(mktemp -d)
trap 'rm -rf "$forecast_dir"' EXIT
cp common.py forecast.py inputs.json experiment.txt calibration.csv "$forecast_dir/"
(cd "$forecast_dir" && python3 forecast.py)
cp "$forecast_dir/predictions.csv" ./
python3 apparatus.py
python3 score.py
python3 shooting/shoot.py --experiment . --output shooting/check.csv
