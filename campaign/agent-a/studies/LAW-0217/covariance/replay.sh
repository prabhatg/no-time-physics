#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 follow.sha256 gap.sha256
lean Cov.lean | diff -u Cov.log -
python check.py | diff -u check.log -
echo 'Verified count covariance sum rules, positive pair controls and variance floors'
