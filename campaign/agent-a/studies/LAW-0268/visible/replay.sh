#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
python -B visible.py |diff -u visible.log -
echo 'Visible seed, stress and angular relic calculations passed'
