#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
python -B twins.py | diff -u twins.log -
if [[ ${1:-} != --skip-lean ]];then bash ../proof.sh Cone | diff -u Cone.log -;fi
test "$(grep -c 'depends on axioms' Cone.log)" -eq 3
if grep -E 'error|warning|sorryAx' Cone.log;then exit 1;fi
echo 'Clock and ruler twins, signed memberships and extra event passed'
