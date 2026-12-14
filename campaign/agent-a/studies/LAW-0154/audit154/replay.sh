#!/usr/bin/env bash
set -euo pipefail
python -B audit.py "$@" | diff -u audit.log -
python -B obstruction.py | diff -u obstruction.log -
lean Obstruct.lean | diff -u Obstruct.log -
