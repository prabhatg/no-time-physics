#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 access.sha256 probe.sha256 thermal.sha256
test "$(cut -d' ' -f1-7 front.log|sha256sum|cut -d' ' -f1)" = "$(cat binary.hash)"
lean Front.lean | diff -u lean.log -
for f in guard front check cost access probe thermal setting; do
  python "$f.py" | diff -u "$f.log" -
done
echo 'Verified neutral pulse, 28 receiver rows, binary bounds and joint local exclusions'
