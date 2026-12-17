#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1
sha256sum -c protocol.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -O3 -std=c++17 -ffp-contract=off -fopenmp measure.cpp -o "$tmp/measure"
for args in '10 0 512' '14 0 512' '20 0 384' '28 0 192' '34 0 96' '40 0 32';do
  "$tmp/measure" $args >>"$tmp/raw"
done
sort -n -k1,1 -k2,2 "$tmp/raw" |diff -u data.txt -
python3 fit.py |diff -u fit.log -
echo 'VERIFIED 1728 exact longest chains, three tie rules and fitted diagnostics'
