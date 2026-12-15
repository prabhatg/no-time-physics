#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256
lean Cap.lean|diff -u Cap.log -
for f in scales checks test;do python "$f.py"|diff -u "$f.log" -;done
echo 'Verified capped and full disk certificates'
