#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256 extra.sha256
if [[ ${1:-} != --skip-lean ]]; then bash ../proof.sh Parity |diff -u Parity.log -; fi
python audit.py |diff -u audit.log -
echo 'Double-corner sign rule, Freudenthal supports and tagged connected channels passed'
