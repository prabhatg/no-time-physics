#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
python tests.py|diff -u tests.log -
echo 'Verified kinetic additions, integer controls and charge mismatch'
