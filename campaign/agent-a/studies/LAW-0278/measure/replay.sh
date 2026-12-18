#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256 rival.sha256
if [[ ${1:-} != --skip-lean ]]; then bash ../proof.sh Window |diff -u Window.log -; fi
python test.py |diff -u test.log -
echo 'Subtractions, lower dimensions and finite sample controls passed'
