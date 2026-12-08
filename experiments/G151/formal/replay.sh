#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 check.py
if command -v lean >/dev/null; then lean Ruler.lean; fi
