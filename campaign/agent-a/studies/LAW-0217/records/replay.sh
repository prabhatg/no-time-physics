#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 onset.sha256
lean Tiny.lean |diff -u Tiny.log -
python read.py |diff -u read.log -
echo 'Verified sub-gap geometry, two integrals, loss controls, conditional clock and arm trials'
