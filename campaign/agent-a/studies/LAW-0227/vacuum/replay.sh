#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 grid.sha256
python bounds.py | diff -u bounds.log -
python feedback.py | diff -u feedback.log -
echo 'Verified Poisson barrier, matter-exchange and evolving cone checks'
