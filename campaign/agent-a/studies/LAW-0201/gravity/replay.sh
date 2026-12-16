#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
lean Stress.lean |diff -u lean.log -
for p in spin audit bounds onset transform; do
  python "$p.py" |diff -u "$p.log" -
done
echo 'Verified stress cuts, shared photon and tensor moments, TT obstruction and onset'
