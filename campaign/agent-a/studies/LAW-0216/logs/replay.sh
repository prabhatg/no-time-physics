#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
lean Band.lean | diff -u Band.log -
python check.py | diff -u check.log -
echo 'Verified sharp cubic equality, two band rivals and conditional logarithm comparison'
