#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export LC_ALL=C OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python3 physical.py short
scratch_dir=$(mktemp -d)
trap 'rm -rf "$scratch_dir"' EXIT
cp short-records.json shared.py forecast.py id.txt "$scratch_dir/"
(cd "$scratch_dir" && python3 forecast.py)
cp "$scratch_dir"/{fit.json,forecast.csv,reset-forecast.csv,profile-forecast.csv} .
python3 physical.py held
python3 score.py
