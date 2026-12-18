#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
python -B square.py | diff -u square.log -
if [[ ${1:-} != --skip-lean ]]; then
    bash ../proof.sh Chord | diff -u Chord.log -
fi
echo 'Shared-chord checks passed'
