#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c protocol.sha256
python3 thermal.py | diff -u thermal.log -
echo 'VERIFIED thermal transfer, normalized pair comparison and three Z3 exclusions'
