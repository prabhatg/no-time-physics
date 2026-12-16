#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
lean Spin.lean |diff -u lean.log -
python check.py |diff -u formal.log -
python rates.py |diff -u rates.log -
echo 'Verified threshold spin sums and leading widths'
