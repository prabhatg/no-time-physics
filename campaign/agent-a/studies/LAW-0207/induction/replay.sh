#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c extension.sha256
sha256sum --quiet -c proper.sha256
lean Bounds.lean | diff -u lean.log -
python guard.py | diff -u guard.log -
python bound.py | diff -u caps.csv -
python shared.py | diff -u shared.log -
python magnetic.py | diff -u magnetic.log -
python proper.py | diff -u proper.log -
echo "Verified split hierarchy, screened induction bounds and common heat profile"
