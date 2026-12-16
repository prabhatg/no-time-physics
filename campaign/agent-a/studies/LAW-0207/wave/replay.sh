#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
lean Wave.lean|diff -u lean.log -
for task in algebra finite; do
 python "$task.py"|diff -u "$task.log" -
done
echo 'Verified Darboux squeeze, tail bounds, two-wave curvature discriminator'
