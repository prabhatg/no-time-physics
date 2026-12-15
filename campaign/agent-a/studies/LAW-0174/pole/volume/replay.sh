#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256 routed.sha256
python check.py |diff -u check.log -
echo 'VERIFIED volume convention, Poisson phase and smearing, four Z3 exclusions'
