#!/bin/bash
set -euo pipefail
d=$1
g++ -O3 -std=c++17 -ffp-contract=off ../fields/joint.cpp -o "$d/joint"
g++ -O3 -std=c++17 -ffp-contract=off ../fields/magnet.cpp -o "$d/magnet"
for h in 0 1; do
 f="$d/8-12-$h"
 "$d/joint" 8 12 "$h" 600 384 4 "$f.bin" > "$f.obs"
 "$d/magnet" 8 12 "$f.bin" > "$f.magnet"
done
grep '  8-12-' ../fields/streams.sha256 |(cd "$d"; sha256sum -c --quiet -)
