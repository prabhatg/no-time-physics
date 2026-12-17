#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum -c --quiet freeze.sha256
lean Spin.lean |diff -u lean.log -
for x in guards clifford test contact coefficients flux
do
  python "$x.py" |diff -u "$x.log" -
done
echo 'Verified scalar, Wilson and overlap shifts, contact sensitivity, color and flux vacuum controls'
