#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256 extension.sha256
lean Ward.lean | diff -u lean.log -
python guards.py | diff -u guards.log -
python probe.py | diff -u probe.log -
python paired.py | diff -u paired.log -
echo 'Ward, static and paired actuator comparisons reproduced'
