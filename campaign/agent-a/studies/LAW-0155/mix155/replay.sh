#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
python -B mix.py | diff -u mix.log -
python -B special.py | diff -u special.log -
