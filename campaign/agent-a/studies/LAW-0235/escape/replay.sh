#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 added.sha256
python escape.py |diff -u escape.log -
echo 'Verified time-dependent center, static jets and conditional principal obstruction'
