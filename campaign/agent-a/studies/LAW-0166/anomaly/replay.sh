#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c protocol.sha256
python3 audit.py | diff -u audit.log -
echo 'VERIFIED anomaly audit replay'
