#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
python bounds.py | diff -u bounds.log -
echo "Verified clock, chord and three-setting dispersion bounds"
