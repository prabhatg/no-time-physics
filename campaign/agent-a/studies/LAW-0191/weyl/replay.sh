#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256
sha256sum -c history.sha256
lean Null.lean | diff -u Null.log -
python joint.py | diff -u joint.log -
python jointcheck.py
python checks.py | diff -u checks.log -
d=$(mktemp -d)
trap 'rm -rf -- "$d"' EXIT
bash edge.sh "$d" >"$d/edge.log" 2>&1 & pid=$!
bash build.sh "$d" >"$d/results.log"
python ../compare.py results.log "$d/results.log"
wait "$pid" || { cat "$d/edge.log";exit 1; }
python ../compare.py edge.log "$d/edge.log"
cat "$d/edge.log"
echo 'Weyl primal and dual certificates verified'
