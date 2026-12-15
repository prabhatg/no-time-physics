#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 LC_ALL=C
unset PYTHONOPTIMIZE PYTHONPATH
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sha256sum -c freeze.sha256 inherited.sha256
lean Tail.lean | diff -u Tail.log -
cases=(8 16 32 40 48 64)
bash lines.sh "${cases[@]}" | diff -u lines.csv -
bash run.sh "${cases[@]}" | diff -u levels.csv -
bash tight.sh 48 64 | diff -u tight.csv -
python score.py levels.csv "$tmp/scores" tight.csv lines.csv | diff -u trends.csv -
diff -u scores.csv "$tmp/scores"
echo 'Checked 36 scalar boxes, exact finite photon tails and 12 cap trends.'
