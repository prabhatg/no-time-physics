#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
python -B rescue.py |diff -u rescue.log -
echo 'Paired rescue and explicit breaking tests passed'
