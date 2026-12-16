#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
lean Strong.lean | diff -u Strong.log -
python interior.py | diff -u interior.log -
echo 'Verified continuum strong duality, uniqueness, strict budget feasibility and moment enclosure'
