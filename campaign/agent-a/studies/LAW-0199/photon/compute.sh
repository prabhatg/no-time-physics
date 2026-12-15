#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
d=$1
g++ -std=c++17 -O3 -ffp-contract=off -fno-fast-math model.cpp -o "$d/model"
one(){
 local case=$1
 p=$d/$case
 mkdir -p "$p"
 IFS=- read -r L W b <<<"$case"
 python ladder.py "$L" "$W" "$b" 256 >"$p/256"
 python mesh.py "$L" "$W" "$b" |"$d/model" "$L" "$p" "$W" "$b"
 python check.py "$d" "$case" >"$p/cert" 2>"$p/err" || { tail "$p/err" >&2;exit 1; }
 rm -f "$p"/line*
}
cases=()
for b in 10000 3 4 9919 5 6 200;do
 for w in 8 16 12;do cases+=("$((48*w))-$w-$b");done
done
cases+=("384-8-201")
jobs=()
for case in "${cases[@]}";do
 one "$case" >"$d/$case.log" &
 jobs+=("$!")
 if ((${#jobs[@]}>=${WORKERS:-5})); then
   wait "${jobs[0]}"
   jobs=("${jobs[@]:1}")
 fi
done
for id in "${jobs[@]}";do wait "$id";done
for case in "${cases[@]}";do cat "$d/$case/cert";done
