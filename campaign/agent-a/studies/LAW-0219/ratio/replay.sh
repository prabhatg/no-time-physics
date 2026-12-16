#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 extension.sha256
lean Gate.lean | diff -u Gate.log -
python verify.py | diff -u verify.log -
echo 'Verified finite four-step gate, gain bounds, rational controls and primitive shear factors'
