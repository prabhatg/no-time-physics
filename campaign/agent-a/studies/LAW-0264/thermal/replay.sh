#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py *.cpp build.sh "$d/"
(cd "$d"; python power.py; g++ -O3 -ffp-contract=off -std=c++17 power.cpp -o test; ./test) | diff -u power.log -
(cd "$d"; bash build.sh; python compare.py) | diff -u compare.log -
(cd "$d"; python electroweak.py) | diff -u electroweak.log -
echo 'Thermal winding comparison passed'
