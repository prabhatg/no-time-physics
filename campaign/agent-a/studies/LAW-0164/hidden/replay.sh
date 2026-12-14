#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256 branch.sha256
python -B check.py | diff -u check.log -
echo 'VERIFIED hidden characters, D4 orbit, gauge beta and benchmark scale bounds'
