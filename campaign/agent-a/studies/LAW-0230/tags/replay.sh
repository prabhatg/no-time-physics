#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 noise.sha256 extension.sha256
python check.py | diff -u check.log -
echo "Verified count trigger, ruler, atom window and energy screens"
