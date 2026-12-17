#!/bin/bash
set -euo pipefail
if [ "$#" -eq 0 ];then
  tmp=$(mktemp -d)
  trap 'rm -rf "$tmp"' EXIT
else
  mkdir "$1"
  tmp=$(realpath "$1")
fi
g++ -O3 -std=c++17 -ffp-contract=off compact.cpp -o "$tmp/compact"
for m in 1 4;do
  for L in 3 4 6 8;do
    for h in 0 1;do
      (cd "$tmp" && ./compact "$L" "$h" "0.$m" "U$m$L$h" > "p$m$L$h") &
    done
    if [ "$L" -eq 6 ]; then wait; fi
  done
  wait
done
python -B sample.py "$tmp"
for j in 1 2 3;do
  (cd "$tmp" && ./compact 6 1 0.1 "V6$j" "$j" > "e6$j") &
done
for h in 0 1;do
  (cd "$tmp" && ./compact 4 "$h" 0.1 "V4$h" 2 > "e4$h") &
done
wait
python -B sector.py "$tmp"
(cd "$tmp" && sha256sum --quiet -c -) <chains.sha256
