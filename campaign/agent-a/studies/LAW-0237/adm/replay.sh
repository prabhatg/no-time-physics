#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 extra.sha256
python compare.py |diff -u compare.log -
echo 'Verified general-link ADM reduction and revised sound shift'
