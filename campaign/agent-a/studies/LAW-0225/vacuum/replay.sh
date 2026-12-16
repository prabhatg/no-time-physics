#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
python evidence.py | diff -u evidence.log -
echo 'Verified conditional evidence, matched third moments and nested signs'
