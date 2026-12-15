#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256
lean Shift.lean | diff -u lean.log -
for file in guards spectral dimer; do python "$file.py" | diff -u "$file.log" - ; done
echo 'Cloud, charge and dimer audit reproduced'
