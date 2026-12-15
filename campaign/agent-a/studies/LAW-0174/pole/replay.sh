#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256
python rank.py | diff -u rank.log -
python response.py | diff -u response.log -
echo "VERIFIED tidal residue, signed null-cone ranks through degree five, three directions, four Z3 exclusions"
