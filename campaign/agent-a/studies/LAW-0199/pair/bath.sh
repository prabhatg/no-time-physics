#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$1
g++ -std=c++17 -O3 -ffp-contract=off -fno-fast-math verify.cpp -o "$d/verify"
for L in 8 64 192 288 384;do
 W=8;if (( L==288 ));then W=12;fi
 python propose.py "$L" "$W" >"$d/c$L"
 python mesh.py "$L" "$W" 2|"$d/verify" "$L" "$W" "$d"
done
