#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 extra.sha256 jordan.sha256
python response.py | diff -u response.log -
echo "Verified vacuum sectors, induced curvature and pole controls"
