#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 ratio.sha256
lean Dual.lean | diff -u lean.log -
for f in solve bracket shape ratio;do python "$f.py" | diff -u "$f.log" -;done
echo 'Verified sharp intensity duality and the joint paired-scale enclosure'
