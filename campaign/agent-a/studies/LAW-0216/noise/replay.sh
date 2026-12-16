#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 follow.sha256
lean Cusp.lean | diff -u Cusp.log -
python checks.py | diff -u checks.log -
echo 'Verified cusp concentration, ordinary counts and repeated-chain moment thresholds'
