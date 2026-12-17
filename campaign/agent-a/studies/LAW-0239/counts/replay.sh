#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 extra.sha256
for test in transfer fastest
do
    python "$test.py" | diff -u "$test.log" -
done
echo 'Verified fastest cones, clock and spatial transfer, nuisance witnesses'
