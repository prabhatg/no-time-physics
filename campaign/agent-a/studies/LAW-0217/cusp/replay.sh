#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 soft.sha256
lean Moments.lean | diff -u Moments.log -
python powers.py | diff -u powers.log -
echo 'Verified rank-two cusp exponents, count threshold, saturation, primitive planar controls and soft-profile bounds'
