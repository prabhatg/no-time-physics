#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C
sha256sum --quiet -c design.sha256
python -B propagate.py | diff -u propagate.log -
python -B propagate.py ../lattice/{base,box,fine,seed,step,fall,half,launch,resolve}.gw | diff -u bins.log -
python -B summarize.py bins.log | diff -u comparison.md -
echo 'tensor transfer, bin and strain checks passed'
