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
python3 score.py "$d" > "$d/score.log"
python3 conversion.py "$d"
python3 infer.py "$d"
(cd "$d"; sha256sum -c "$s/conversion.sha256")
python3 test_conversion.py "$d" > "$d/flags.log"
(cd "$d"; sha256sum -c "$s/outputs.sha256")
cmp score.json "$d/score.json"
cmp conversion.json "$d/conversion.json"
python3 plot.py "$d" "$d/battery.svg"
cmp battery.svg "$d/battery.svg"
"${LEAN:-lean}" Battery.lean
python3 verify_z3.py
echo 'LAW-0079 replayed both registrations, records, forecasts, scores, proofs and chart.'
