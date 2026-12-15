#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c plan.sha256
lean Pairing.lean | diff -u lean.log -
python guards.py | diff -u guards.log -
python check.py | diff -u check.log -
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
if python check.py 1/37000 >"$d/bad" 2>&1;then exit 1;fi
grep -q AssertionError "$d/bad"
cat check.log
echo 'Rejected unsupported strengthening to 1/37000.'
