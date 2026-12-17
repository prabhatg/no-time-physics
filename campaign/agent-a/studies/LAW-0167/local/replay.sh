#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c protocol.sha256 additions.sha256
python3 -B cones.py | diff -u cones.log -
echo 'VERIFIED local overlap, 13 Z3 checks and 153 independent lens integrals'
