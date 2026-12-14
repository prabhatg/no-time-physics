#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c protocol.sha256 additional.sha256
python3 -B probability.py | diff -u probability.log -
python3 -B cones.py | diff -u cones.log -
echo 'VERIFIED risk, six Z3 exclusions and fixed-volume continuum probabilities'
