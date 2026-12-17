#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
python -B interference.py | diff -u interference.log -
echo 'Separated pulse interference checks passed'
