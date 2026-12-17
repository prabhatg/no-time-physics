#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
sha256sum --quiet -c design.sha256
for name in proofs scan band;do python -B "$name.py" | diff -u "$name.log" -;done
echo 'Global order-sector branch, cubic and instability checks passed'
