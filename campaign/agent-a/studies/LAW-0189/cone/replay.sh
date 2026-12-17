#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256
lean Cone.lean | diff -u Cone.log -
for name in audit velocity tails adversary aliases; do
  python -B "$name.py" | diff -u "$name.log" -
done
echo 'Front and continuation checks reproduced'
