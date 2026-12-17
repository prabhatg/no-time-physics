#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C
sha256sum --quiet -c MANIFEST.sha256
sha256sum --quiet -c freeze.sha256 atom.sha256 budget.sha256 ceiling.sha256 improve.sha256 infrared.sha256 joint.sha256 mu.sha256 multiscale.sha256 production.sha256 split.sha256 stability.sha256
lean Screen.lean |diff -u lean.log -
lean Vacuum.lean |diff -u vacuum.log -
lean Ground.lean |diff -u ground.log -
for m in formal atomcheck;do python "$m.py"|diff -u "$m.log" -;done
echo 'Verified spectral, kinetic, magnetic and energy algebra'
d=$(mktemp -d)
trap 'rm -rf -- "$d"' EXIT
jobs=()
parts=(pair stress rival induction order color)
for m in "${parts[@]}"; do
 bash "$m/replay.sh" >"$d/$m" 2>&1 &
 jobs+=("$!")
done
for m in decay improve; do
 (python "$m.py"|diff -u "$m.log" -) >"$d/$m" 2>&1 &
 jobs+=("$!")
done
for m in line measure corrected atom budget mu production split joint ceiling stability;do python "$m.py"|diff -u "$m.log" -;done
python plot.py|diff -u figure.svg -
status=0
for p in "${jobs[@]}";do wait "$p" || status=1;done
for m in "${parts[@]}" decay improve;do cat "$d/$m";done
test "$status" = 0
sha256sum --quiet -c MANIFEST.sha256
echo 'Verified LAW-0208 including spectral inversion, positronium, candidate spectra and contact stability'
