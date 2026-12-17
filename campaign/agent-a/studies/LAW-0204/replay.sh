#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c MANIFEST.sha256
sha256sum --quiet -c freeze.sha256 extension.sha256 positive.sha256 wave/combined.sha256
lean Scales.lean |diff -u lean.log -
for name in algebra gravity bridge positive; do python "$name.py" |diff -u "$name.log" -; done
python plot.py |diff -u figure.svg -
echo "Verified shear signs and calibrated crossover, finite differences, moment bound and figure"
d=$(mktemp -d)
trap 'rm -rf -- "$d"' EXIT
jobs=()
parts=(wave source boost order spin photon rival)
for m in "${parts[@]}"; do
 bash "$m/replay.sh" >"$d/$m" 2>&1 &
 jobs+=("$!")
done
status=0
for p in "${jobs[@]}";do wait "$p" || status=1;done
for m in "${parts[@]}";do cat "$d/$m";done
test "$status" = 0
sha256sum --quiet -c MANIFEST.sha256
echo 'Verified LAW-0204'
