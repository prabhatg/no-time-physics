#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
python odds.py | diff -u odds.log -
echo "Verified prospective calibrated alarm evidence and survival until stopping"
