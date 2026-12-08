#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python3 acquire.py
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
cp common.py reduce.py geometry.py forecast.py ledger.py experiment.txt short-work.json b51-meter.json short-meters.csv short-clock.csv "$stage/"
(cd "$stage" && python3 reduce.py && python3 forecast.py)
cp "$stage/source-tomography.json" "$stage/precision.csv" "$stage/predictions.csv" .
if [[ ${1:-all} != forecast ]]; then python3 held.py && python3 score.py; fi
