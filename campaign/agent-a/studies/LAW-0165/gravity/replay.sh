#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c protocol.sha256
python -B check.py | diff -u check.log -
echo 'VERIFIED gravity audit, 18 Z3 checks and two matching four-volume histories'
