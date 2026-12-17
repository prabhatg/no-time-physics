#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
lean Lines.lean | diff -u Lines.log -
python panel.py | diff -u panel.csv -
python score.py | diff -u score.log -
echo 'Verified retained-line bounds, clock and arm panels, and scale rivals'
