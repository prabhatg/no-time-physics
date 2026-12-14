#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c protocol.sha256 area.sha256
python -B audit.py | diff -u audit.log -
echo 'VERIFIED axion anomaly, action targets, rotation bounds, eight Z3 checks'
