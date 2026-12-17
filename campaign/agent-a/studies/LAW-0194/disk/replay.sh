#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
sha256sum -c freeze.sha256 extension.sha256
lean Disk.lean | diff -u Disk.log -
python smt.py | diff -u smt.log -
python derive.py | diff -u endpoints.csv -
python check.py | diff -u check.log -
cat check.log
