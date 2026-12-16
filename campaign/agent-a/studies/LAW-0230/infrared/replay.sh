#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
python check.py | diff -u check.log -
echo 'Verified causal record ambiguity, finite mixed rise and phase budget'
