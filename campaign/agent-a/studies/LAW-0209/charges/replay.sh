#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
sha256sum --quiet -c freeze.sha256 extension.sha256 fix.sha256
lean Bills.lean | diff -u lean.log -
python guard.py | diff -u guard.log -
python score.py | diff -u output.log -
echo "Verified charge variants, spacelike data and common stress"
