#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
python -B audit.py | diff -u audit.log -
echo 'Geodesic pressure, cap innovations and retarded carrier passed'
