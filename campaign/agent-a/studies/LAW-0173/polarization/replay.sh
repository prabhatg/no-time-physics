#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c protocol.sha256 extension.sha256
python score.py | diff -u score.log -
python inverse.py | diff -u inverse.log -
echo "VERIFIED stress polarization and inversion, Z3 6 exclusions and 3 controls"
