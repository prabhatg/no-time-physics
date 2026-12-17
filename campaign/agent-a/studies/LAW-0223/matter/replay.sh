#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet --check freeze.sha256 closure.sha256 gauge.sha256 square.sha256 ratio.sha256 equal.sha256
lean Matter.lean | diff -u Matter.log -
python check.py | diff -u check.log -
python closure.py | diff -u closure.log -
python gauge.py | diff -u gauge.log -
echo "Verified reciprocal convexity, paired null fields, charge-gravity ratio and induced gauge action"
