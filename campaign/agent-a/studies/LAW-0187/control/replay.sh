#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=.. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum -c freeze.sha256
lean Port.lean | diff -u Port.log -
for test in audit kernel spectral local cone ports; do
  python -B "$test.py" | diff -u "$test.log" -
done
echo 'Retarded checks reproduced'
