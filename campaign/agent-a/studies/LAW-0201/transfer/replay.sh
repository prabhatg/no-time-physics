#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256
lean Hops.lean |diff -u lean.log -
for script in verify cost iso control gravity moments;do
  python "$script.py" |diff -u "$script.log" -
done
echo 'Verified positive reservoir, 54 work pairs, 108 time refinements, switched path bounds and free control'
