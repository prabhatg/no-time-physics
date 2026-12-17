#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 extra.sha256
python angular.py | diff -u angular.log -
python checks.py | diff -u checks.log -
echo 'Verified static tangent-plane nonlinear response, vector probe and scale comparison'
