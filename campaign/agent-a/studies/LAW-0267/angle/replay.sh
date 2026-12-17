#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
python -B bounds.py |diff -u bounds.log -
python -B delay.py |diff -u delay.log -
echo 'Hidden radiation, entropy and angular transfer passed'
