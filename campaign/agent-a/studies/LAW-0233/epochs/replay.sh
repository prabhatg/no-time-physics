#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 supplement.sha256
python epoch.py | diff -u epoch.log -
echo 'Verified expansion calibration, conditional epoch masses and GW screen'
