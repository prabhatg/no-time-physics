#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256 tail.sha256 erasure.sha256 tail-extra.sha256
lean Compact.lean | diff -u lean.log -
for file in check trial residual erase; do python "$file.py" | diff -u "$file.log" - ; done
echo 'Charged interference and log-tail tests reproduced'
