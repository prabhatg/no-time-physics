#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
python -B spectral.py | diff -u spectral.log -
python -B ward.py | diff -u ward.log -
if [[ ${1:-} != --skip-lean ]]; then bash ../proof.sh Kernel | diff -u Kernel.log -; fi
test "$(grep -c 'depends on axioms' Kernel.log)" -eq 5
if grep -E 'error|warning|sorryAx' Kernel.log;then exit 1;fi
echo 'Mass shell, retarded stability and charge tests passed'
