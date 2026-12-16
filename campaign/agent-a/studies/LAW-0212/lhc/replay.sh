#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 relic.sha256
python check.py | diff -u check.log -
echo "Verified collider interval comparisons and conditional relic abundance bounds"
