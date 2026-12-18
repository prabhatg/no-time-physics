#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256
if [[ ${1:-} != --skip-lean ]]; then bash ../proof.sh Bounds | diff -u Bounds.log -; fi
test "$(grep -c 'depends on axioms' Bounds.log)" -eq 3
if grep -E 'error|warning|sorryAx' Bounds.log;then exit 1;fi
python -B budget.py | diff -u budget.log -
python -B test.py | diff -u test.log -
echo 'Thawing fit and compensation budget passed'
