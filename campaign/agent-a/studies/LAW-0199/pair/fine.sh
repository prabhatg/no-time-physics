#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$1
g++ -std=c++17 -O3 -ffp-contract=off -fno-fast-math verify.cpp -o "$d/vfine"
one(){
 L=$1;W=$((L/48))
 python propose.py "$L" "$W" >"$d/c$L"
 python mesh.py "$L" "$W" 2|"$d/vfine" "$L" "$W" "$d"
}
one 576 >"$d/f576" &
job=$!
one 768 >"$d/f768"
wait "$job"
cat "$d/f576" "$d/f768"
