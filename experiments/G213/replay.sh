#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
cp experiment.txt common.py predict.py "$out/"
if [[ -f timing-inputs.json ]]; then
    cp timing-inputs.json "$out/"
else
    sha256sum -c provider.txt > /dev/null
    cp short-records.json "$out/"
fi
(cd "$out" && python3 predict.py)
cp "$out/predictions.csv" .
if [[ ${1:-all} != forecast ]]; then
    python3 apparatus.py
    python3 score.py
fi
