#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c extension.sha256
lean Area.lean | diff -u lean.log -
python certify.py | diff -u certify.log -
python score.py | diff -u data.csv -
python null.py | diff -u null.log -
echo "Verified area, curvature contact and matched entropy null"
