#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
python -B check.py |diff -u check.log -
echo 'Grassmann mass complement and two-chirality cubature passed'
