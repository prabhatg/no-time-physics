#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
python photon.py | diff -u photon.log -
echo 'Verified gauge placement, clock and propagation signatures and threshold tests'
