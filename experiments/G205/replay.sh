#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
cp common.py predict.py calibration.json experiment.txt "$out/"
[[ ! -f star-input.json ]] || cp star-input.json "$out/"
(cd "$out" && python3 predict.py)
cp "$out/predictions.csv" .
[[ ! -f "$out/star-forecast.csv" ]] || cp "$out/star-forecast.csv" .
if [[ ${1:-all} != forecast ]]; then
    python3 apparatus.py
    python3 score.py
fi
if [[ ${1:-all} != forecast ]]; then python3 rival_sensitivity.py; fi
