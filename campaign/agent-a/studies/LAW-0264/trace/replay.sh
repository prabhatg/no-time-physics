#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python -B plasma.py >"$tmp"
diff -u plasma.log "$tmp"
echo "Equilibrium threshold and action tests passed"
