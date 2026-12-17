#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 LC_ALL=C
sha256sum --quiet -c freeze.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
bash compile.sh "$d"
python baseline.py |diff -u baseline.log -
python plasma.py |diff -u plasma.log -
python axial.py "$d/low" |diff -u axial.log -
python slopes.py |diff -u slopes.log -
python fit.py |diff -u fit.log -
python late.py "$d/propagate.so" |diff -u late.log -
echo 'Verified lower scales, hot plasma refit, late wave and crossover failure.'
