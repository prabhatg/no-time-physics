#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
lean Rates.lean
python3 check.py
