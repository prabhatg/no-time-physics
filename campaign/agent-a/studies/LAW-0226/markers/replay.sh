#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
python -B check.py | diff -u check.log -
sha256sum --quiet -c triangle.sha256
python -B triangle.py | diff -u triangle.log -
echo 'Verified named-marker overlap, angle, coverage and off-center controls'
