#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
sha256sum --quiet -c freeze.sha256 extension.sha256 winding.sha256
python bound.py | diff -u bound.log -
python trace.py | diff -u trace.log -
python winding.py | diff -u winding.log -
python collide.py | diff -u grid.log -
if [[ "${1:-}" != --skip-lean ]];then
 bash runlean.sh | diff -u Wall.log -
fi
test "$(grep -c axioms Wall.log)" -eq 13
if grep -E 'warning:|error:|sorryAx' Wall.log;then exit 1;fi
test "$(grep -h ' unsat$' bound.log trace.log|wc -l)" -eq 9
test "$(grep -h ' sat$' bound.log trace.log|wc -l)" -eq 3
echo 'Wall dressing, closing slab and trace correction verified'
