#!/bin/bash
set -euo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -O3 -march=native solve.cpp -o "$tmp/solve"
g++ -O3 -march=native check.cpp -o "$tmp/check"
echo L,d,radius,E0Lo,E2Hi
for L in "$@"; do
 python bound.py "$L" 1 7 1 > "$tmp/grid"
 "$tmp/solve" tight < "$tmp/grid" | "$tmp/check" "$tmp/grid" tight
done
