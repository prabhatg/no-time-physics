#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 tail.sha256
python check.py | diff -u check.log -
python tail.py | diff -u tail.log -
echo 'Verified parity-even matter counts, mass scan, vector positivity and joint exclusion'
