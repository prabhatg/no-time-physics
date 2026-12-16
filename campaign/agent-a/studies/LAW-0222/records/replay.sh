#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet --check freeze.sha256 apex-freeze.sha256
lean Thinning.lean | diff -u Thinning.log -
python3 check.py | diff -u check.log -
echo 'Verified LAW-0222 stationary factor and apex attack'
