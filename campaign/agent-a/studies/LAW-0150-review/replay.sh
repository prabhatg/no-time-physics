#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")"
mode=${1:-certificate}
case $mode in certificate|quick|full) ;; *) exit 2;;esac
sha256sum --quiet -c MANIFEST.sha256
base=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R . "$tmp/"
cd "$tmp"
python first.py |diff -u first.log -
echo 'VERIFIED joint space and mixed coefficients'
python review.py > solver.out
grep -v '^witness' solver.out |diff -u <(grep -v '^witness' z3.log) -
lean Review.lean
python weight_rival.py |diff -u rival.log -
python benchmark.py |diff -u benchmark.log -
echo 'VERIFIED Lean, Z3, adversarial polynomial and benchmark'
if [[ $mode = full ]];then bash census/replay.sh full;else bash census/replay.sh;fi
(cd census;python arc_check.py |diff -u arc.log -)
echo 'VERIFIED fixed arc projections'
bash dump/replay.sh "$mode"
cd joint
if [[ $mode != certificate ]];then
 python export.py >export.log
 flags=(-std=c++17 -O3 -fopenmp -fsanitize=signed-integer-overflow -fno-sanitize-recover=all)
 export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}
 g++ "${flags[@]}" passive.cpp -o passive
 ./passive |diff -u passive.log -
 for alg in original fused;do
   if [[ $alg = original ]];then
     g++ "${flags[@]}" joint.cpp -o tree
     degrees=(3 4)
     if [[ $mode = full ]];then degrees+=(5 6);fi
   else
     g++ "${flags[@]}" -DFUSED joint.cpp -o tree
     degrees=(3 4)
     if [[ $mode = full ]];then degrees+=(7);fi
   fi
   for d in "${degrees[@]}";do
     ./tree "$d" 2>tree.log || { tail tree.log; exit 1; }
     cmp "A$d.dat" "$base/joint/A$d.dat"
     echo VERIFIED "$alg" "$d"
   done
 done
fi
python audit.py |diff -u audit.log -
python seven.py |diff -u seven.log -
python witness.py |diff -u witness.log -
echo 'VERIFIED coefficient audit, moving projections, lift rank and algebraic witness'
