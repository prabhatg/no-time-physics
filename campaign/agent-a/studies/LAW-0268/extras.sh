#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256
python supplement.py |diff -u supplement.log -
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
mkdir "$d/lattice"
cp draw.py "$d/"
cp lattice/{late,long,only}.csv "$d/lattice/"
(cd "$d";python draw.py)
cmp "$d/pressure.svg" pressure.svg
echo 'Resolution stresses, detector comparison, pressure figure and final manifest passed'
