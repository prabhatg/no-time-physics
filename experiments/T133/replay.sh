#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 LC_ALL=C
python3 physical.py short
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
cp forecast.py shared.py id.txt short-records.json "$stage/"
(cd "$stage" && python3 forecast.py)
cp "$stage"/{fit.json,forecast.csv.gz} .
python3 physical.py held
python3 score.py
