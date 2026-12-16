#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 extension.sha256
lean Shear.lean | diff -u Shear.log -
lean Ratio.lean | diff -u Ratio.log -
python check.py | diff -u check.log -
echo "Verified gravitational loop and moment comparison"
