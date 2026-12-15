#!/usr/bin/env bash
set -euo pipefail
out=$1
mkdir -p "$out"
g++ -O3 -std=c++17 -ffp-contract=off sample.cpp -o "$out/sample"
pids=()
for tag in 240 241 260 261 280 281 440 441; do
 "$out/sample" "${tag:0:1}" "${tag:1:1}" 12 "${tag:2:1}" 1 64 "$out/$tag.bin" >"$out/$tag.obs" &
 pids+=($!)
done
for p in "${pids[@]}"; do wait "$p"; done
(cd "$out" && sha256sum *.obs *.bin)
