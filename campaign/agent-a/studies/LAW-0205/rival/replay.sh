#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c construction.sha256
sha256sum --quiet -c extra.sha256
sha256sum --quiet -c allocation.sha256
lean Minimax.lean | diff -u lean.log -
python guard.py | diff -u guard.log -
python score.py | diff -u score.log -
python allocation.py | diff -u allocation.log -
echo "Verified sharp positivity separator, physical poles, contact rivals and independent allocation"
