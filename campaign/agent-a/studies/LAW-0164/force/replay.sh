#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c protocol.sha256 supplemental.sha256
python audit.py |diff -u audit.log -
echo 'VERIFIED force audit, eight Z3 checks, two-source transfer and signed response windows'
