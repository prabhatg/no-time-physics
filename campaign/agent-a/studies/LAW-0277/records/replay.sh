#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
if [[ ${1:-} != --skip-lean ]]; then bash ../proof.sh Turns | diff -u Turns.log -; fi
python read.py | diff -u read.log -
echo 'Neutral clock and transverse shape replay passed'
