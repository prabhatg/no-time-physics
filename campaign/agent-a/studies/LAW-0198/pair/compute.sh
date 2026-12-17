#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
d=$1
g++ -std=c++17 -O3 -ffp-contract=off -fno-fast-math model.cpp -o "$d/model"
cases=(384-8-0 512-8-0 768-8-0 576-12-0 768-16-0 384-8-1 576-12-1 768-16-1 384-8-2 576-12-2 512-8-2 768-8-2 768-16-2)
one(){
 local case=$1
 echo "$case"
 p=$d/$case
 mkdir -p "$p"
 for n in 128 256;do python ladder.py ${case//-/ } "$n" .8 1.052 1.054 1.063 1.065 1.1 1.2 1.3 >"$p/$n"; done
 IFS=- read -r L W b <<<"$case"
 python mesh.py "$L" "$W" "$b"|"$d/model" "$L" "$p" "$W" "$b"
}
jobs=()
for case in "${cases[@]}";do
 one "$case" >"$d/$case.log" &
 jobs+=("$!")
 if ((${#jobs[@]}>=${WORKERS:-3})); then
   wait "${jobs[0]}"
   jobs=("${jobs[@]:1}")
 fi
done
for id in "${jobs[@]}";do wait "$id";done
for case in "${cases[@]}";do cat "$d/$case.log";done
