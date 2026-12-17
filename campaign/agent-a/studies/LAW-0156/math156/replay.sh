#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
python -B certify.py | diff -u test.log -
python -B ambient.py | diff -u quartic.log -
