#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
for n in work check ratios; do python "$n.py" | diff -u "$n.log" -; done
echo 'Verified leading heavy triplet loops, rational polarizations, interference and charge rivals'
