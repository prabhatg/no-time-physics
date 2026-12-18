#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256 extra.sha256
if [[ ${1:-} != --skip-lean ]]; then bash ../proof.sh Relic | diff -u Relic.log -; fi
python -B check.py | diff -u checks.log -
echo 'Sterile coin, branch capacity and fixed-epoch heating screens passed'
