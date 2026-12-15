#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256 soft.sha256 ewald.sha256
lean Pole.lean |diff -u lean.log -
python guard.py |diff -u guard.log -
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
ulimit -c 0
g++ -O3 -ffp-contract=off -fno-fast-math large.cpp -o "$d/test"
one(){
 id=$1-$2-$3
 (python large.py "$1"; python large.py "$2"; cat "trial-$id.txt") | "$d/test" "$@" >"$d/$id" 2>"$d/$id.log" || { cat "$d/$id.log"; return 1; }
}
jobs=()
while read -r -a row;do
 one "${row[@]}" &
 jobs+=("$!")
 if (( ${#jobs[@]} == 4 ));then wait "${jobs[0]}"; jobs=("${jobs[@]:1}");fi
done < inputs
for j in "${jobs[@]}";do wait "$j";done
while read -r l t u rest;do cat "$d/$l-$t-$u";done <inputs |diff -u verified.txt -
python score.py >"$d/tab" 2>"$d/fit"
diff -u scores.csv "$d/tab"
diff -u fit.log "$d/fit"
python audit.py
python ewald.py |diff -u ewald.log -
if { (python large.py 384;python large.py 8;cat trial-384-8-0.txt) | "$d/test" 384 8 0 1.01 1.02 1.9265 1.92761 1.411856 1.411871 2.75165 2.744 >"$d/wrong" 2>"$d/why"; } 2>/dev/null;then exit 1;fi
grep -q 'Assertion' "$d/why"
cat fit.log
echo 'Verified 11 infrared and width cases and rejected a false charge bound.'
