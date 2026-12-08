#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 physical.py short
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
cp shared.py model.py forecast.py id.txt short-records.json piston-short.json "$stage/"
(cd "$stage" && python3 forecast.py)
cp "$stage"/{fit.json,forecast.csv,bath-forecast.csv} .
python3 physical.py held
cp conditional.py blind-pickup.csv.gz "$stage/"
(cd "$stage" && python3 conditional.py)
cp "$stage/conditional.csv.gz" .
python3 score.py
