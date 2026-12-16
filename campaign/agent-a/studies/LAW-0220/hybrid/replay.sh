#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 mass.sha256
lean Shared.lean |diff -u Shared.log -
python check.py |diff -u check.log -
echo 'Verified shared bulk arrivals, compact bounds, two-leg variance and unit-mass control'
