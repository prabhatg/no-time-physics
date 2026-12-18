#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
python -B check.py | diff -u check.log -
if [[ ${1:-} != --skip-lean ]]; then bash ../proof.sh Energy | diff -u Energy.log -; fi
test "$(grep -c 'depends on axioms' Energy.log)" -eq 3
if grep -E 'warning|error|sorryAx' Energy.log; then exit 1; fi
echo 'Canonical injection and signed stress covariance audit passed'
