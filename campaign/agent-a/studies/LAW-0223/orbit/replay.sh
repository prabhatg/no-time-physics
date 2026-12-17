#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 density.sha256
lean Cost.lean | diff -u Cost.log -
python check.py | diff -u check.log -
echo 'Verified positive-product orbits, independently retained turn budget and density bounds'
