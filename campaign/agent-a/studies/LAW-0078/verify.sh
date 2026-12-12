#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
s=$PWD
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
python3 issuer.py "$d"
python3 forecast.py "$d"
(cd "$d"; sha256sum -c "$s/frozen.sha256")
python3 score.py "$d" > "$d/log"
(cd "$d"; sha256sum -c "$s/outputs.sha256")
cmp scores.json "$d/scores.json"
python3 bank_forecast.py "$d/bank.json"
(cd "$d"; sha256sum -c "$s/bank.sha256")
python3 dark.py
python3 bank_check.py "$d/bank.json" | cmp - bank.txt
python3 plot.py "$d" "$d/detector.svg"
cmp detector.svg "$d/detector.svg"
"${LEAN:-lean}" Detector.lean
python3 verify_z3.py
echo 'LAW-0078 verified, including the width-seven forecast miss.'
