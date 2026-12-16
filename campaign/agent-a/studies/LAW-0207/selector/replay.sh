#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
lean Selector.lean|diff -u lean.log -
for f in guard counts surface;do python "$f.py"|diff -u "$f.log" -;done
echo 'Verified spectral selector, throughput lower bound and closed-face equivalence'
