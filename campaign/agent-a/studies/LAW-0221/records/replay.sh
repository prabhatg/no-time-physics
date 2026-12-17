#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
lean Superpose.lean | diff -u Superpose.log -
python check.py | diff -u check.log -
echo 'Verified all-layer interval estimates, adaptive tag selection, monitored loss and conformal rival'
