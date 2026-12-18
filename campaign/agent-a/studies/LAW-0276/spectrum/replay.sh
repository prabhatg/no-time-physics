#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
if [[ ${1:-} != --skip-lean ]]; then bash ../proof.sh Spectral |diff -u Spectral.log -;fi
test "$(grep -c 'depends on axioms' Spectral.log)" -eq 3
if grep -E 'warning|error|sorryAx' Spectral.log;then exit 1;fi
python -B check.py|diff -u check.log -
echo 'Spectral witness, norm price and timelike holdout passed'
