#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 repair.sha256
lean Delay.lean | diff -u Delay.log -
python check.py | diff -u check.log -
echo 'Verified short timelike layer resets, reversal cost and contraction of fixed routing'
