#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256 moments.sha256
python -B bounds.py|diff -u bounds.log -
echo 'Integrated pressure, virial, short-window and visible entropy checks passed'
