#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum -c --quiet freeze.sha256
lean Trace.lean |diff -u Trace.log -
python check.py |diff -u check.log -
echo 'Verified magnetic trace, replica rival, slope bounds and finite fields'
