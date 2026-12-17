#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256 cusp.sha256 seeds.sha256 stress.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
lean Window.lean | diff -u Window.log -
python continuum.py | diff -u continuum.log -
python algebra.py | diff -u algebra.log -
python check.py | diff -u check.log -
python seeds.py "$d" | diff -u seeds.log -
python seedcheck.py "$d"
python probe.py > "$d/probe.csv"
python close.py > "$d/close.log"
python compare.py "$d"
echo 'SJ variance, null cusp and continuum control verified'
