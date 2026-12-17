#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c design.sha256
for name in phase gauge; do
    python -B "$name.py" | diff -u "$name.log" -
done
echo 'Phase, cold response and reduced gauge checks passed'
