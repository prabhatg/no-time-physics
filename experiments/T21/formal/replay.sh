#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
lean RouteFrames.lean
python3 check.py
