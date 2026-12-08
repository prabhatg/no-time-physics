#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python3 calibrate.py
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
cp calibration.json design.json predict.py "$stage/"
(cd "$stage" && python3 predict.py)
cp "$stage/forecast.csv" .
python3 score.py
