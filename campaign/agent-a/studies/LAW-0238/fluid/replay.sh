#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 additional.sha256
python fluid.py | diff -u fluid.log -
echo "Verified barotropic profile, angular fluid response and regular feedback bound"
