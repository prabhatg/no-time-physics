#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 LC_ALL=C
sha256sum -c MANIFEST.sha256 --quiet
sha256sum -c freeze.sha256 records.sha256 joint.sha256 order.sha256 cell.sha256 mode.sha256
src=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -r . "$tmp/study"
cd "$tmp/study"
lean Transport.lean | diff -u Transport.log -
test "$(wc -l < Transport.log)" -eq 57
if grep -Eq 'sorryAx|ofReduceBool|native' Transport.log;then exit 1;fi
echo 'VERIFIED 57 Lean results'
for file in horizon collision joint transfer cert audit mode subspace oscillator;do
 python "$file.py" | diff -u "$file.log" -
 echo "VERIFIED $file"
done
cmp modes.dat "$src/modes.dat"
cmp subspace.dat "$src/subspace.dat"
for dir in entropy kinetic thermal matter; do bash "$dir/replay.sh";done
test "$(cat cert.log */*.log|grep -c ' unsat')" -eq 60
test "$(grep -c ' sat$' cert.log)" -eq 5
echo 'VERIFIED Z3 60 exclusions and 5 controls'
g++ -O3 -std=c++17 diamond.cpp -o "$tmp/diamond"
"$tmp/diamond" | diff -u diamond.dat -
python distance.py |diff -u distance.log -
echo 'VERIFIED 288 paired order-only ruler cases'
bash chain/replay.sh
python figure.py
cmp order.svg "$src/order.svg"
echo 'VERIFIED chart. Physics identification and independent external review remain open.'
