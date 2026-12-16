#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 bins.sha256 pilot.sha256
lean Covers.lean |diff -u Covers.log -
python check.py |diff -u check.log -
echo 'Verified nearest null covers, tag-free calibration bounds, finite resolution and gain and noise controls'
