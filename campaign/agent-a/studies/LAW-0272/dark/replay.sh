#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c design.sha256 extension.sha256 screening.sha256 bracket.sha256
for k in bound yields; do
    python -B "$k.py" | diff -u "$k.log" -
done
echo 'dark coupled yields, screened controls and Arb comparison passed'
