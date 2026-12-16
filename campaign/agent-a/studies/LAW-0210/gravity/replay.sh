#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c freeze.sha256
lean Gravity.lean|diff -u gravity.log -
lean Vacuum.lean|diff -u vacuum.log -
for m in formal weight witness;do python "$m.py"|diff -u "$m.log" -;done
echo 'Verified gravitational response, composition gates and twelve fixed event-density readings'
sha256sum --quiet -c schur.sha256 refinement.sha256
lean Schur.lean|diff -u schur-lean.log -
python bands.py|diff -u bands.log -
PYTHONPATH=.. python schur.py|diff -u schur.log -
python refine.py|diff -u refine.log -
echo 'Verified the independent relativistic Schur certificate'
