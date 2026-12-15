#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c protocol.sha256 extension.sha256
python3 -B audit.py | diff -u audit.log -
echo 'VERIFIED conserved source tests, shear covariance and 9 Z3 exclusions'
