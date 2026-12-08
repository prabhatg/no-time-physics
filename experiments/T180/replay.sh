#!/usr/bin/env bash
set -eu
export LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")"
python3 collect.py
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
cp id.txt base.py design.json cal-input.json calibration.json local-records.csv predict.py forecast_kernel.py "$stage/"
(cd "$stage" && python3 predict.py)
cp "$stage/predictions.csv" .
python3 evaluate.py
python3 score.py
