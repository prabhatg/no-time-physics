#!/bin/bash
set -euo pipefail
w=$(mktemp -d)
trap 'rm -rf "$w"' EXIT
g++ -std=c++17 -O3 -ffp-contract=off -fno-fast-math large.cpp -o "$w/check"
for n in 384 512;do
 { python large.py "$n"
   if test "$n" = 384;then head -2 trial.txt;else tail -2 trial.txt;fi
 } | "$w/check" "$n"
done
