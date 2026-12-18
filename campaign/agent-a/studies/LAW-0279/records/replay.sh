#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256 extra.sha256 precision.sha256
if [[ ${1:-} != --skip-lean ]]; then bash ../proof.sh Ramsey | diff -u Ramsey.log -; fi
python -B read.py | diff -u read.log -
echo 'Ramsey layer, twist, alias and precision checks passed'
