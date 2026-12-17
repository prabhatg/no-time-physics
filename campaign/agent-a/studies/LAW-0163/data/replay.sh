#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c design.sha256
python audit.py | diff -u audit.log -
echo 'VERIFIED rational charge enclosures, raw clock calibration and scalar response rivals'
