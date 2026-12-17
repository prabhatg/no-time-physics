#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c extension.sha256
lean Mass.lean | diff -u lean.log -
for name in algebra commutators embed rotation; do
 python "$name.py" | diff -u "$name.log" -
done
echo 'Verified two-vector strip, invariant mass completion, spin-zero commutators and internal rotation failures'
