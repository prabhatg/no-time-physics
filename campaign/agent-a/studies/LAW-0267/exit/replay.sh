#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c design.sha256 extension.sha256
for name in challenge capacity gain; do
    python -B "$name.py" |diff -u "$name.log" -
done
echo 'Zero-burst pressure, daughter phase space and swept gain passed'
