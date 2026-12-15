#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 extra.sha256 curvature.sha256 average.sha256
lean Frame.lean | diff -u lean.log -
python guards.py | diff -u guards.log -
python mesh.py | diff -u mesh.txt -
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
g++ -O3 -std=c++17 -fno-fast-math -ffp-contract=off solve.cpp -o "$d/solve"
"$d/solve" <mesh.txt | diff -u result.log -
for f in independent thermal decide curvature average; do
    python "$f.py" | diff -u "$f.log" -
done
echo 'Verified frame obstruction, four lapse transfers, Tolman line and redshift controls'
