#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256
python -B check.py | diff -u check.log -
if [ "${1:-}" != --skip-lean ]; then
    bash proof.sh | diff -u Factor.log -
fi
test "$(grep -c 'depends on axioms' Factor.log)" -eq 5
if grep -E 'warning|error|sorryAx' Factor.log; then exit 1; fi
echo 'No-scale contacts, local Hessian and restricted isometry passed'
