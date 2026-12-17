#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 joint.sha256 extension.sha256
export PYTHONDONTWRITEBYTECODE=1
python gauge.py | diff -u gauge.log -
python split.py | diff -u split.log -
if [[ ${1:-} != --skip-lean ]];then
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
  lean -j2 Gauge.lean | diff -u Gauge.log -
fi
echo 'Verified winding and joint observable'
