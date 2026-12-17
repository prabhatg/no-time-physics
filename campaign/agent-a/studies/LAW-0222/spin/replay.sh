#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 aperture.sha256
lean Spin.lean |diff -u Spin.log -
python check.py |diff -u check.log -
echo 'Verified paired spin cones, finite aperture, vector ghost and Dirac heat ordering'
