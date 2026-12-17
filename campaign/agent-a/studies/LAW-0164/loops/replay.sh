#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c forecast.sha256 extra.sha256
python -B matching.py | diff -u matching.log -
echo 'VERIFIED fixed-pole electron matching, sensitivity and 4 Z3 checks'
