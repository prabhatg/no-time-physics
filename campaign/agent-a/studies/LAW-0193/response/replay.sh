#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256 smooth.sha256
d=$(mktemp -d)
trap 'rm -rf -- "$d"' EXIT
lean Flux.lean | diff -u Flux.log -
for f in guard cut cutcheck smooth diamond diamondcheck;do
  python "$f.py"|diff -u "$f.log" -
done
g++ -std=c++17 -O3 schur.cpp -o "$d/schur"
python seek.py "$d"
python verify.py "$d/schur" "$d" |diff -u spin.log -
python action.py >"$d/scan"
python compare.py "$d/scan"|diff -u compare.log -
echo 'Verified smeared spin bounds, vacuum controls and numerical phase comparison'
