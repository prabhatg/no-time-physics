#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c protocol.sha256 wave-design.sha256
python verify.py | diff -u verify.log -
echo 'VERIFIED independent cone, coherent displacement, 6 Z3 exclusions'
