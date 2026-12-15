#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
d=$(mktemp -d)
trap 'rm -rf -- "$d"' EXIT
python dressed.py 1024,65 |diff -u proof.log -
g++ -std=c++17 -O3 schur.cpp -o "$d/schur"
python upper.py "$d/schur" |diff -u upper.log -
echo "Exact field-only threshold 66"
