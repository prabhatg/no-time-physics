#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c protocol.sha256
python -B beam.py |diff -u beam.log -
echo 'VERIFIED wall arithmetic, Gamma recursion, 3 Z3 exclusions'
