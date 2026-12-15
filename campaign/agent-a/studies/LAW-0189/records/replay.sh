#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256 cohort.sha256 sea.sha256
lean Detector.lean | diff -u Detector.log -
python -B guards.py | diff -u guards.log -
python -B free.py | diff -u free.log -
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
bash states.sh "$tmp"
python -B orbit.py "$tmp" >"$tmp/orbit.log"
python -B compare.py orbit.log "$tmp/orbit.log"
echo 'Verified projected windings, shell clock and holonomy check'
