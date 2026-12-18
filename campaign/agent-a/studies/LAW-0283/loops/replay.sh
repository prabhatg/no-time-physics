#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256 strip.sha256 dual.sha256
python -B strip.py | diff -u strip.log -
python -B dual.py | diff -u dual.log -
if [[ ${1:-} != --skip-lean ]]; then bash ../proof.sh Loop | diff -u Loop.log -;fi
echo 'Closed-loop strip, cube extremum and alternative center assignments passed'
