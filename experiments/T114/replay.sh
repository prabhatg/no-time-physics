#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python3 calibrate.py
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
cp common.py predict.py short-records.json plan.json id.txt "$stage/"
(cd "$stage" && python3 predict.py)
cp "$stage/forecast.csv.gz" .
python3 measure.py
python3 score.py
