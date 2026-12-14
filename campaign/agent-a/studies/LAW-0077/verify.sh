#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
s=$PWD
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
python3 reference.py "$d/benchmark.npz"
python3 predict.py "$d/forecast.npz"
python3 repair_forecast.py "$d/repair.npz"
python3 repair_issue.py "$d/repair-reference.npz"
python3 local_predict.py "$d/new.npz"
python3 local_issue.py "$d/new-ref.npz"
(cd "$d"; sha256sum -c "$s/frozen.sha256"; sha256sum -c "$s/repair.sha256"; sha256sum -c "$s/local.sha256")
python3 score.py "$d" | cmp - verdict.txt
python3 exact.py "$d" | cmp - exact.txt
python3 repair_check.py "$d" | cmp - repair.txt
python3 local_score.py "$d" | cmp - local.txt
python3 autonomy.py "$d" | cmp - autonomy.txt
python3 support.py "$d" | cmp - support.txt
(cd "$d"; sha256sum -c "$s/outputs.sha256")
python3 plot.py "$d" "$d/gauge.svg"
cmp gauge.svg "$d/gauge.svg"
"${LEAN:-lean}" Gauge.lean
python3 verify_z3.py
echo 'LAW-0077 all three registrations replayed, including both predicted and unexpected failures.'
