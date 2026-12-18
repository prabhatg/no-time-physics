#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256 parity.sha256 bulk.sha256 line.sha256
for f in twist line; do python -B "$f.py" | diff -u "$f.log" -; done
if [[ ${1:-} != --skip-lean ]]; then bash ../proof.sh Ring | diff -u Ring.log -; fi
echo "twist checks passed"
