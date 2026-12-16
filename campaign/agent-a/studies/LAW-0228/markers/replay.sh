#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
python score.py | diff -u score.log -
sha256sum --quiet -c refine.sha256
python refine.py | diff -u refine.log -
echo 'Verified marker budget, hidden turns and flash recovery'
