#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
python epochs.py | diff -u epochs.log -
echo 'Verified peak calibration and mode constraints'
