#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
python -B beams.py | diff -u beams.log -
python -B interval.py | diff -u interval.log -
echo 'Matched terminal charge, signed focusing and photon contrast passed'
