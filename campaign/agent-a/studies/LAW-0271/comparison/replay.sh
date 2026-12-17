#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
if [ "${1:-}" != --skip-lean ]; then
  bash proof.sh | diff -u Continuous.log -
fi
test "$(grep -c 'depends on axioms' Continuous.log)" -eq 19
if grep -E 'sorryAx|error|warning' Continuous.log; then exit 1; fi
echo 'Continuous comparison and mapped bound checked against stored axiom list'
