#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256 extension.sha256 edges.sha256
python -B bridge.py | diff -u bridge.log -
python -B edges.py | diff -u edges.log -
if [[ ${1:-} != --skip-lean ]]; then
    bash proof.sh | diff -u Edges.log -
fi
test "$(grep -c 'depends on axioms' Edges.log)" -eq 4
if grep -E 'sorryAx|error:|warning:' Edges.log; then exit 1; fi
echo 'Charged band edges and scalar metric perturbation checks passed'
