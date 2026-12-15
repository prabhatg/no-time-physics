#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256 rival.sha256
for t in bounds spectrum challenge; do python "$t.py" | diff -u "$t.log" -; done
lean Band.lean | diff -u lean.log -
echo 'Band, magnetic cell and velocity audit reproduced'
