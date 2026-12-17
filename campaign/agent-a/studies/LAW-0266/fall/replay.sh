#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python -B bridge.py | diff -u bridge.log -
python -B stage.py | diff -u stage.log -
echo 'Matched fall and energy transfer passed'
