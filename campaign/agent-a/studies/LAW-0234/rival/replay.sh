#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 extra.sha256 screen.sha256
python challenge.py | diff -u challenge.log -
echo 'Verified Einstein inverse, focusing null and barotrope challenges'
