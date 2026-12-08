#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
lean Pooled.lean
python3 check.py
