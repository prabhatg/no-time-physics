#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
sha256sum -c freeze.sha256 extra.sha256 ruler.sha256
lean Contour.lean |diff -u lean.log -
python guards.py|diff -u guards.log -
python diagnose.py >"$tmp/results.csv" &
job=$!
python verify.py |diff -u verify.log -
python ruler.py |diff -u ruler.log -
python echo.py
python cert.py 128 256 |diff -u cert.log -
wait "$job"
python compare.py "$tmp/results.csv"
echo 'Verified contour support, Ward rank, split noise and clock controls'
