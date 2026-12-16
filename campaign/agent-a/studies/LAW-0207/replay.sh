#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C
sha256sum --quiet -c MANIFEST.sha256
sha256sum --quiet -c freeze.sha256 elastic.sha256 real.sha256 running.sha256 transfer.sha256 window.sha256 common.sha256
lean Pole.lean|diff -u lean.log -
lean Common.lean|diff -u common-lean.log -
for m in algebra trace split;do python "$m.py"|diff -u "$m.log" -;done
echo 'Verified pole algebra, spin contraction and translation identities'
d=$(mktemp -d)
trap 'rm -rf -- "$d"' EXIT
jobs=()
parts=(pair stress rival induction order color realcheck commonpair density sharp info selector wave)
for m in "${parts[@]}"; do
 bash "$m/replay.sh" >"$d/$m" 2>&1 &
 jobs+=("$!")
done
for m in pole metric dressed real;do
 (python "$m.py"|diff -u "$m.log" -) >"$d/$m" 2>&1 &
 jobs+=("$!")
done
status=0
for p in "${jobs[@]}";do wait "$p" || status=1;done
for m in "${parts[@]}" pole metric dressed real;do cat "$d/$m";done
test "$status" = 0
echo 'Verified complex poles, elastic moments, metric response and three-body intervals'
for m in coupled running transfer window common;do python "$m.py"|diff -u "$m.log" -;done
python plot.py |diff -u figure.svg -
sha256sum --quiet -c MANIFEST.sha256
echo 'Verified LAW-0207 including running triangle, detector transfer and kinetic alternatives'
