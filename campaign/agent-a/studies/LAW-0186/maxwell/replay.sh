#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH=.. PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256 extension.sha256 check.sha256
lean Thin.lean |diff -u Thin.log -
for name in algebra compare;do python -B "$name.py"|diff -u "$name.log" -;done
if [[ ${1:-} == --full ]];then
 bash gen.sh |diff -u rows.dat -
 bash gen.sh extra.py |diff -u extra.dat -
 python -B isolation.py |diff -u isolation.log -
fi
echo 'Verified Maxwell smearing'
