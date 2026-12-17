#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
python sky.py | diff -u sky.log -
echo 'Verified dust reconstruction, gains, coherence and density'
