#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
python -B screen.py |diff -u screen.log -
python -B shell.py |diff -u shell.log -
echo 'Color feedback onset and screening consistency passed'
