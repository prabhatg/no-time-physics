#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
python counterflow.py | diff -u counterflow.log -
echo "Verified two-current transverse and parallel counterflows"
