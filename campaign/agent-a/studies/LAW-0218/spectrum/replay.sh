#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 refinement.sha256 soft.sha256
lean Hops.lean |diff -u Hops.log -
python moments.py |diff -u moments.log -
echo 'Verified spectral series, signs, remainder, tower coefficients and rational alternatives'
