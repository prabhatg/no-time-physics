#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python3 run.py
python3 formal.py
if command -v lean >/dev/null 2>&1; then
  lean Endpoint.lean
fi
