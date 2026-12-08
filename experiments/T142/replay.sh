#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 physical.py short
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
cp forecast.py shared.py id.txt short-records.json "$stage/"
(cd "$stage" && python3 forecast.py)
cp "$stage"/{forecast.csv,fit.json} .
if [ -f "$stage/forecast-words.csv" ]; then cp "$stage/forecast-words.csv" .; fi
python3 physical.py held
python3 score.py
