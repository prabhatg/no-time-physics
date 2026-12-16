#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 extra.sha256
lean Schwinger.lean |diff -u Schwinger.log -
python check.py |diff -u check.log -
echo 'Verified Schwinger expansion, electric and magnetic apertures, residual bounds and excited mode'
