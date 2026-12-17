#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 moment.sha256
lean Poles.lean |diff -u Poles.log -
python check.py |diff -u check.log -
echo 'Verified electric poles, vacuum decay, detector rivals and trace sum rule'
