#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum -c freeze.sha256 crossing.sha256
lean Pole.lean|diff -u lean.log -
python guard.py|diff -u guard.log -
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
g++ -O3 -std=c++17 -ffp-contract=off -fno-fast-math large.cpp -o "$d/test"
one(){
 id=$1-$2
 (python large.py "$1"; python large.py "$1"; cat "trial-$1-$1-$2.txt") | "$d/test" "$@" >"$d/$id" 2>"$d/$id.log" || { cat "$d/$id.log";return 1; }
}
jobs=()
while read -r -a r;do
 one "${r[@]}" &
 jobs+=("$!")
done <inputs
for j in "${jobs[@]}";do wait "$j";done
while read -r l m rest;do cat "$d/$l-$m";done <inputs|diff -u verified.txt -
python score.py|diff -u scores.csv -
echo 'Verified unrestricted photon brackets, translated weight, and matched regulators'
