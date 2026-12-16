#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
python check.py | diff -u check.log -
echo 'Verified coherence shapes, gain and hidden controls, information, power and odds'
