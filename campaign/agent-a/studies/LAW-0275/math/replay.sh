#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
if [[ ${1:-} != --skip-lean ]]; then bash ../proof.sh ConeReview | diff -u ConeReview.log -; fi
python -B check.py | diff -u check.log -
echo 'Causal-cone iteration, uniqueness and fixed-point checks passed'
