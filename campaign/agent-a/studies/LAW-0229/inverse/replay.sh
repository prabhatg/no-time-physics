#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
python check.py | diff -u check.log -
echo 'Verified split poles, exact cancellation, beat timing and finite-horizon risk'
