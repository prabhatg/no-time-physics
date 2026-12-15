#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
w=$(mktemp -d)
trap 'rm -rf -- "$w"' EXIT
sha256sum -c freeze.sha256 extension.sha256
lean Axis.lean |diff -u lean.log -
python guards.py |diff -u guards.log -
python challenge.py 20 30 --pilot >"$w/raw.txt"
python challenge.py 24 36 >"$w/refine.txt"
python period.py >"$w/period.log"
python swap.py >"$w/swap.log"
python compare.py "$w"
