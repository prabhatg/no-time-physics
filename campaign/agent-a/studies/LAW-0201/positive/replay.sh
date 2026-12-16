#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
lean Check.lean|diff -u lean.log -
for i in outer elastic calibrate guards feedback;do python "$i.py"|diff -u "$i.log" -;done
python vertex.py |diff -u data.csv -
echo 'Verified positive form factors, elastic control, spin-two sum rule and charge cost'
