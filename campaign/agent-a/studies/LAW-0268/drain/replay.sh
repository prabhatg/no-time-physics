#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c design.sha256
export PYTHONDONTWRITEBYTECODE=1
python3 radiation.py | diff -u radiation.log -
