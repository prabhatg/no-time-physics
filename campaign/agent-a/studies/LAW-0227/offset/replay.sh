#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 drift.sha256
python offset.py raw |diff -u counts.csv -
python offset.py |diff -u offset.log -
python drift.py |diff -u drift.log -
echo 'Offset, conditional overlap likelihood and adversarial gain tests passed'
