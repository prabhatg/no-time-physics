#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c frozen.sha256
python check.py | diff -u check.log -
