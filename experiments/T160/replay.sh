#!/usr/bin/env bash
set -eu
export LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")"
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
cp source-meter.json design.json id.txt torsion.json forecast.py theory.py common.py "$stage/"
(cd "$stage" && python3 forecast.py)
cp "$stage/predictions.csv" .
python3 evaluate.py
python3 score.py
