#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python -B check.py | diff -u check.log -
lean Chamber.lean | diff -u Chamber.log -
