#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256 hybrid.sha256
for n in match hybrid pole;do
    python -B "$n.py" |diff -u "$n.log" -
done
echo 'Gauge schedules, hybrid assignments and pole checks passed'
