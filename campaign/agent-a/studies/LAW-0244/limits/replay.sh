#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
python screen.py | diff -u screen.log -
echo 'Verified Lee table, contour interpolation and ideal background scales'
