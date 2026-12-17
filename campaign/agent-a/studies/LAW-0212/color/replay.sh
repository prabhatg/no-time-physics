#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 bulk.sha256
lean Periodic.lean | diff -u lean.log -
for name in verify score; do python "$name.py" | diff -u "$name.log" -; done
echo 'Verified periodic mirror algebra, nonresonance cells and independent orbital controls'
sha256sum --quiet -c six.sha256
python six.py | diff -u six.log -
echo 'Verified six-group continuum color counts and spectator assumptions'
