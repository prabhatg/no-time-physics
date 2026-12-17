#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
lean Moments.lean|diff -u lean.log -
python guards.py|diff -u guards.log -
python integrals.py|diff -u scales.csv -
for i in readings neutral cuts;do python "$i.py"|diff -u "$i.csv" -;done
echo 'Verified resolved-channel moment obstructions, nine positive collective spectra, sign brackets and pole controls'
