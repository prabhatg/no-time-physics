#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
python -B loops.py | diff -u loops.log -
echo 'Chiral source gas, Haar square and intersecting cycles passed'
