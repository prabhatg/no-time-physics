#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
python -B check.py | diff -u check.log -
echo 'Compressed SN and conditional acoustic angle checks passed'
