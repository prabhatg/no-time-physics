#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c design.sha256 stress.sha256
if [ "${1:-}" != --skip-lean ];then
    bash ../proof.sh Rival | diff -u Rival.log -
fi
test "$(grep -c 'depends on axioms' Rival.log)" -eq 8
if grep -E 'error|warning|sorryAx' Rival.log;then exit 1;fi
python -B control.py|diff -u control.log -
echo 'Noncommuting and dyadic controls passed'
