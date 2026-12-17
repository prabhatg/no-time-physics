#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c ratio.sha256
lean Match.lean | diff -u lean.log -
for p in formal ratio_check hard continuum ratio; do
   python "$p.py" | diff -u "$p.log" -
done
echo 'Verified hard matching, dressed radiation and paired clocks'
