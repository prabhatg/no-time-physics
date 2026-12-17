#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256
lean Global.lean | diff -u lean.log -
python guards.py | diff -u guards.log -
python check.py | diff -u check.log -
echo 'Verified global degree, dyadic motion, normalization and force controls'
