#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256
python -B audit.py | diff -u audit.log -
if [[ ${1:-} != --skip-lean ]]; then bash ../proof.sh Shape | diff -u Shape.log -; fi
test "$(grep -c 'depends on axioms' Shape.log)" -eq 5
if grep -E 'warning|error|sorryAx' Shape.log;then exit 1;fi
echo 'Mass-shell kinetic, exchange, radiation shape and pressure checks passed'
