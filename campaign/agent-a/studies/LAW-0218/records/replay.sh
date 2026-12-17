#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
lean Coincidence.lean | diff -u Coincidence.log -
python verify.py | diff -u verify.log -
echo 'Verified shrinking diamond bound, line flags, selected pair calibration, two-readout controls and separate clock and arm boxes'
