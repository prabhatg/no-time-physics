#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256 extra.sha256
if [[ ${1:-} != --skip-lean ]];then bash ../proof.sh Vacuum |diff -u Vacuum.log -;fi
python -B test.py |diff -u test.log -
echo 'Vacuum split, supertrace and three-mass curvature audit passed'
