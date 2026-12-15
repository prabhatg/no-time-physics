#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c plan.sha256
lean Cuts.lean |diff -u lean.log -
python guards.py |diff -u guards.log -
python derive.py |diff -u witness.txt -
python check.py |diff -u check.log -
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sed '1s/2052171/2052172/' witness.txt >"$tmp/bad"
if python check.py "$tmp/bad" >"$tmp/out" 2>&1; then exit 1; fi
grep -q AssertionError "$tmp/out"
sed '3s/1\/12870/1\/12871/' witness.txt >"$tmp/bad"
if python check.py "$tmp/bad" >"$tmp/out" 2>&1; then exit 1; fi
grep -q AssertionError "$tmp/out"
cat check.log
echo 'Rejected an inflated shell rate and a forged quadrature rule.'
