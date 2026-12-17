#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
if [[ ${1:-} != --skip-lean ]];then bash ../proof.sh Bound | diff -u Bound.log -;fi
test "$(grep -c 'depends on axioms' Bound.log)" -eq 4
if grep -E 'error|warning|sorryAx' Bound.log;then exit 1;fi
python -B angular.py | diff -u angular.log -
echo 'Nonacceleration distances, drift and joint tails passed'
