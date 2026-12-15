#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 LC_ALL=C
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c freeze.sha256
lean Maxwell.lean |diff -u lean.log -
python ward.py|diff -u ward.log -
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
python calibrate.py >"$d/cal"
python - "$d/cal" <<'PY'
import sys
for a,b in zip(open('calibration.log'),open(sys.argv[1]),strict=True):
 x,y=a.split();w,z=b.split()
 assert w==x and abs(float(y)-float(z))<1e-8
PY
bash compute.sh "$d" |sort |diff -u cert.csv -
cp cert.csv score.py prior.csv "$d"
(cd "$d";python score.py) |diff -u scores.csv -
for f in shell.csv intercepts.csv;do diff -u "$f" "$d/$f";done
echo 'Verified photon shells, Wilson operator, transfer and regulator controls'
