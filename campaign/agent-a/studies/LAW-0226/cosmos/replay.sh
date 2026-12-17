#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
python cosmos.py | diff -u cosmos.log -
echo "Verified signed diffusion, effective density ratios and synthetic evidence"
