#!/bin/bash
set -euo pipefail
out=$1
mkdir -p "$out"
g++ -O3 -std=c++17 -ffp-contract=off sample.cpp -o "$out/sample"
pids=()
for s in 24 34 26;do
 for hot in 0 1;do
  for m in 1 4;do
   tag=$s$hot$m
   "$out/sample" "${s:0:1}" "${s:1:1}" 12 "$hot" "$m" 128 "$out/$tag.bin" >"$out/$tag.obs" &
   pids+=($!)
  done
 done
 for p in "${pids[@]}";do wait "$p";done
 pids=()
done
(cd "$out" && sha256sum *.obs *.bin)
