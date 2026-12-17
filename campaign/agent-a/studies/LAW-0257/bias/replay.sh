#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
sha256sum --quiet -c freeze.sha256
python audit.py | diff -u audit.log -
if [[ "${1:-}" != --skip-lean ]];then
 bash runlean.sh | diff -u Tension.log -
fi
test "$(grep -c axioms Tension.log)" -eq 10
if grep -E 'warning:|error:|sorryAx' Tension.log;then exit 1;fi
test "$(grep -c ' unsat$' audit.log)" -eq 6
test "$(grep -c ' sat$' audit.log)" -eq 3
echo 'Verified wall tension and bias audit'
