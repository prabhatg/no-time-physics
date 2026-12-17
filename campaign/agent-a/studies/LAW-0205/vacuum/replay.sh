#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c extension.sha256
lean Filter.lean | diff -u lean.log -
python guards.py | diff -u guards.log -
python sharper.py | diff -u sharper.log -
python score.py | diff -u panel.log -
python direct.py | diff -u direct.csv -
python check.py
