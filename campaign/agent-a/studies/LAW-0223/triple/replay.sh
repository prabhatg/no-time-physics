#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 unequal.sha256 mean.sha256
lean Triple.lean | diff -u Triple.log -
python check.py | diff -u check.log -
echo 'Verified three-step target, chart controls, overlap and decay'
