#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c extra.sha256
lean Orbit.lean|diff -u lean.log -
for f in bounds heritage orbit curves pulse efficiency sources;do python "$f.py"|diff -u "$f.log" -;done
echo 'Verified colored Gauss orbit, twist and competitor bounds, six-path geometry, pulsed selection and randomized detector risks'
