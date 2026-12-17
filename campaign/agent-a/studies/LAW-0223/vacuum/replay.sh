#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 density.sha256
lean PastVolume.lean | diff -u PastVolume.log -
python check.py | diff -u check.log -
echo 'Verified causal past volume, signed vacuum probabilities and closure'
