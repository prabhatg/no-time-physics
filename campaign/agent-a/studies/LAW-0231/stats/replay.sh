#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 add.sha256
python onset.py | diff -u onset.log -
echo 'Verified fixed-mode onset, count errors, exposure and synthetic evidence'
