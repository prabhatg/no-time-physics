#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c limits.sha256
sha256sum --quiet -c budget.sha256
lean Guard.lean | diff -u lean.log -
python guard.py | diff -u guard.log -
python limits.py | diff -u limits.log -
python budget.py | diff -u budget.log -
python check.py | diff -u check.log -
echo 'LAW-0209 exact spacelike rival verified'
