#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c freeze.sha256
lean Null.lean | diff -u lean.log -
python guard.py | diff -u guard.log -
python witness.py | diff -u witness.log -
python bright.py | diff -u bright.log -
echo 'Verified density ambiguity and three-family screened transfer'
