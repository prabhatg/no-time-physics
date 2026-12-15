#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c freeze.sha256 add.sha256 finite.sha256
lean Ward.lean |diff -u lean.log -
python guard.py |diff -u guard.log -
python hol.py |diff -u hol.log -
python finite.py |diff -u finite.log -
python bulk.py |diff -u bulk.log -
python check.py |diff -u check.log -
echo 'Verified twist tests, bulk bounds and noncommuting controls'
