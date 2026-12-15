#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
sha256sum -c protocol.sha256 rival.sha256
python check.py | diff -u check.log -
python rival.py | diff -u rival.log -
echo 'VERIFIED port entropy, horizon interval counts and two calibrated rivals, 12 Z3 exclusions, 2 controls'
