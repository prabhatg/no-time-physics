#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256 transfer.sha256
python3 -B audit.py | diff -u audit.log -
echo 'VERIFIED JPS rate, radiation, packet audit and 10 Z3 exclusions'
