#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 extend.sha256 inherited.sha256
lean Band.lean | diff -u Band.log -
python check.py | diff -u check.log -
echo 'Band replay passed'
