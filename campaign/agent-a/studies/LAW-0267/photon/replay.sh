#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
python -B bounds.py |diff -u bounds.log -
echo 'Angular source and helicity bounds passed'
