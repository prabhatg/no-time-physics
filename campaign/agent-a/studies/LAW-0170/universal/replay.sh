#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c protocol.sha256
python3 -B audit.py | diff -u audit.log -
echo 'VERIFIED grouping and scalar recoil tests, 12 Z3 exclusions and 2 witnesses'
