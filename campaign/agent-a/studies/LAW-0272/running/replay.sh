#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c design.sha256
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 check.py | tee "$tmp"
diff -u check.log "$tmp"
