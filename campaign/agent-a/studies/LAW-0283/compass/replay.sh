#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
python -B soft.py | diff -u soft.log -
if [[ ${1:-} != --skip-lean ]]; then bash ../proof.sh Plane | diff -u Plane.log -;fi
echo 'Collective plane, cubic instability and axis checks passed'
