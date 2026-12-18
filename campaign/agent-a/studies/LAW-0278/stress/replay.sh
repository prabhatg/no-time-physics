#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
if [[ ${1:-} != --skip-lean ]]; then bash ../proof.sh Stress | diff -u Stress.log -;fi
python -B test.py | diff -u test.log -
echo 'Lapse, strain and conserved step energy passed'
