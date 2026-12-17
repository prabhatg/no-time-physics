#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
python moment.py|diff -u moment.log -
python spin.py|diff -u spin.csv -
for m in extra direct;do python "$m.py"|diff -u "$m.log" -;done
echo "Verified mesh recurrence, spatial overlap, wave signs, curvature, isotropic control and flux"
