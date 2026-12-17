#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c MANIFEST.sha256
sha256sum -c freeze.sha256 core.sha256 join.sha256 tail.sha256 thin.sha256 detector.sha256
if grep -nE '\bsorry\b|\badmit\b|^axiom ' *.lean */*.lean;then exit 1;fi
lean --version
python -V
g++ --version |head -1
python -c 'import z3; print(z3.get_full_version())'
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
root=$PWD
process(){
 case "$1" in
  proofs)
   for f in Minor Hops;do lean "$f.lean"|diff -u "$f.log" -;done
   for f in checks continuum speed;do python "$f.py"|diff -u "$f.log" -;done
   python prior/speed_artifact_b.py|diff -u prior/speed_artifact_b.out -
   python chart.py|diff -u bound.svg - ;;
  scalar)
   (cd "$work"; python "$root/kernel.py" >kernel.log)
   for f in kernel.log pair.csv order.csv;do cmp "$f" "$work/$f";done
   python scores.py |diff -u scores.log - ;;
  rank)
   python rank.py|diff -u rank.log -
   python certify.py |diff -u witness.dat -
   python verify.py |diff -u verify.log - ;;
  charged) python charged.py|diff -u charged.dat - ;;
  detector) python detector.py|diff -u detector.log - ;;
  thin) python thin.py|diff -u thin.log - ;;
  mass)
   g++ -O3 -ffp-contract=off -std=c++17 -shared -fPIC tail.cpp -o "$work/tail.so"
   python tail.py "$work/tail.so"|diff -u tail.log - ;;
  *) bash "$1/replay.sh" ;;
 esac
}
jobs=()
modes=(detector spin gravity color scalar charged mass proofs rank thin photon records meters)
for part in "${modes[@]}";do
 (process "$part"; echo "Verified $part") > "$work/$part.report" 2>&1 &
 jobs+=("$!")
done
rc=0
for job in "${jobs[@]}";do wait "$job" || rc=1;done
for part in "${modes[@]}";do cat "$work/$part.report";done
test "$rc" -eq 0
sha256sum --quiet -c MANIFEST.sha256
echo 'Verified LAW-0188'
