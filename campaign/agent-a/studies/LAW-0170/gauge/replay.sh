#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c protocol.sha256
python3 -B audit.py | diff -u audit.log -
echo 'VERIFIED charge, recoil, shell response and 8 Z3 exclusions'
