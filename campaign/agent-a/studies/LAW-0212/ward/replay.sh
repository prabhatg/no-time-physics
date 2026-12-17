#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 spin.sha256
lean Ward.lean | diff -u Ward.log -
python virtual.py | diff -u virtual.log -
python cut.py | diff -u cut.log -
echo "Verified virtual Ward products, frequency and seagull controls, and polarized two-photon cuts"
