#!/bin/bash
set -euo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -O3 -march=native solve.cpp -o "$tmp/solve"
g++ -O3 -march=native check.cpp -o "$tmp/check"
echo L,invH,X,dG,dE,radius,free,G0Lo,G0Hi,G2Lo,G2Hi,B0Lo,B0Hi,B2Lo,B2Hi
for L in "$@"; do
 for X in 3 5 7; do
  for J in 1 2; do
   if ((L>=32 && X>3)); then python bound.py "$L" "$J" "$X"; else python grid.py 8 "$L" "$J" "$X" 2; fi > "$tmp/grid"
   "$tmp/solve" lines < "$tmp/grid" | "$tmp/check" "$tmp/grid" lines
  done
 done
done
