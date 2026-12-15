#!/usr/bin/env bash
set -euo pipefail
out=$1
g++ -O3 -std=c++17 -ffp-contract=off initial.cpp -o "$out/ring"
pids=()
for f in 0 2 5 10 20; do
 (
 for n in 4 16; do
 for start in 0 1; do
   "$out/ring" "$n" "$f" "$start" > "$out/ring-$n-$f-$start.dat"
 done
 done
 ) &
 pids+=($!)
done
for p in "${pids[@]}";do wait "$p";done
(cd "$out" && sha256sum ring-*.dat)
