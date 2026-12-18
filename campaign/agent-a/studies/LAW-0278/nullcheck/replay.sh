#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
python test.py |diff -u test.log -
echo 'Null-branch work versus noise test passed'
