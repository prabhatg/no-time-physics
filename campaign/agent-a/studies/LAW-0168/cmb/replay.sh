#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c protocol.sha256 addition.sha256
python3 -B test.py | diff -u test.log -
echo 'VERIFIED CMB transfer algebra and angular bounds, 11 Z3 exclusions'
