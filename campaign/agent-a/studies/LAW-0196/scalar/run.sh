#!/bin/bash
set -euo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -O3 -march=native solve.cpp -o "$tmp/solve"
g++ -O3 -march=native check.cpp -o "$tmp/check"
echo W,L,invH,X,weight,cap,dG,dE,radius,keep,E0Lo,E0Hi,T0Lo,T0Hi,k0,E2Lo,E2Hi,T2Lo,T2Hi,k2
for L in "$@"; do
 for X in 3 5 7; do
  for J in 1 2; do
   if ((L>=32 && X>3)); then python bound.py "$L" "$J" "$X"; else python grid.py 8 "$L" "$J" "$X" 2; fi > "$tmp/grid"
   "$tmp/solve" < "$tmp/grid" | "$tmp/check" "$tmp/grid"
  done
 done
done
