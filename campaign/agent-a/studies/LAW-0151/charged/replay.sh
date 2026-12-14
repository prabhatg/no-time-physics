#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
python -B block.py | diff -u run.log -
lean Spectators.lean
echo 'VERIFIED charged branch, quartic coefficients and spectator tests'
