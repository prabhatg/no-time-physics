#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
lean Limits.lean | diff -u lean.log -
python checks.py | diff -u checks.log -
python rate.py | diff -u rate.log -
echo 'Verified charged-pair, interference and LEP coverage screens'
