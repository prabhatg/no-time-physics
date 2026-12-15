#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sha256sum -c freeze.sha256
g++ -O3 -march=native solve.cpp -o "$tmp/solve"
g++ -O3 check.cpp -o "$tmp/check"
python input.py >"$tmp/grid"
"$tmp/solve" <"$tmp/grid" 2>"$tmp/trace" | "$tmp/check" "$tmp/grid" |diff -u levels.csv -
python score.py |diff -u scores.log -
echo 'Verified crossed cubic spectra at both caps and both strengths.'
