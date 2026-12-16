#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 fit.sha256 maxwell.sha256
lean Ceiling.lean | diff -u Ceiling.log -
python check.py | diff -u check.log -
echo 'Verified thermal scalar fit and signed shear ceilings'
