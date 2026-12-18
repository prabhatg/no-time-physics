#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
python -B test.py |diff -u test.log -
echo 'Connected marked metric weights and chiral cycle corrections passed'
