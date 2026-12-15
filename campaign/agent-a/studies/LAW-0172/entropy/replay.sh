#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c protocol.sha256
python3 check.py | diff -u check.log -
echo 'VERIFIED entropy collision checks, eight Z3 exclusions'
