#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256 extension.sha256 calibration.sha256
lean Force.lean |diff -u lean.log -
python smt.py |diff -u smt.log -
python derive.py |diff -u table.txt -
python check.py |diff -u check.log -
cat check.log table.txt
