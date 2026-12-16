#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C
sha256sum --quiet -c MANIFEST.sha256
sha256sum --quiet -c freeze.sha256 review.sha256 bridge.sha256 transfer.sha256
lean Measure.lean |diff -u lean.log -
python algebra.py |diff -u algebra.log -
for name in cuts response ident copies; do python "$name.py" |diff -u "$name.log" -;done
python plot.py|diff -u figure.svg -
echo 'Verified common spectral bound, response and metric vertex, rate ambiguity, clock costs and figure'
d=$(mktemp -d)
trap 'rm -rf -- "$d"' EXIT
jobs=()
parts=(pair cone boost order color vacuum rival)
for m in "${parts[@]}"; do
 bash "$m/replay.sh" >"$d/$m" 2>&1 &
 jobs+=("$!")
done
(python transfer.py |diff -u transfer.log -) >"$d/transfer" 2>&1 &
jobs+=("$!")
status=0
for p in "${jobs[@]}";do wait "$p" || status=1;done
for m in "${parts[@]}" transfer;do cat "$d/$m";done
test "$status" = 0
echo 'Verified matching transfer at the calibrated electric coefficient'
sha256sum --quiet -c MANIFEST.sha256
echo 'Verified LAW-0205'
