#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 paired.sha256 source.sha256
lean Order.lean | diff -u lean.log -
lean Paired.lean | diff -u paired.log -
lean Shape.lean | diff -u shape.log -
for x in scale panel control; do python "$x.py" | diff -u "$x.log" -; done
echo 'Verified Poisson layers, spacelike crossings, boost lapse and independent arm control'
