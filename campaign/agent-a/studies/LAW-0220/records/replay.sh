#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 loss.sha256 revision.sha256
lean Interval.lean |diff -u Interval.log -
python check.py |diff -u check.log -
echo 'Verified same-order moving ruler, clock, aperture risk and conformal detector rival'
