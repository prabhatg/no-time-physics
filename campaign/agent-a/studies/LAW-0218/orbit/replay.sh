#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 radial.sha256
lean Orbit.lean |diff -u Orbit.log -
python check.py |diff -u check.log -
echo 'Verified corrected orbit normalization, Gram and height determinants, radial counts and intensity'
