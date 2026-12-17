#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 critical.sha256
lean Marks.lean |diff -u Marks.log -
python verify.py |diff -u verify.log -
echo 'Verified congruence marks, packing, tile relation and frame counts'
