#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum -c freeze.sha256 extension.sha256
lean Tail.lean |diff -u lean.log -
python guards.py |diff -u guards.log -
python norm.py |diff -u norm.log -
bash crossing/replay.sh &
job=$!
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
bash run.sh '32 1 3' '32 2 3' '48 1 3' '48 2 3' '64 1 3' '64 2 3' 2>"$tmp/log" |diff -u levels.csv -
bash run.sh '32 1 4 tight' '48 1 4 tight' '64 1 4 tight' 2>"$tmp/sharp" |diff -u tight.csv -
python score.py |diff -u scores.csv -
wait "$job"
echo 'Verified all-photon fixed-charge bounds and two mass prescriptions.'
