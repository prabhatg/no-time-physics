#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python census.py "${1:-certificate}" | diff -u census.log -
lean Orders.lean
