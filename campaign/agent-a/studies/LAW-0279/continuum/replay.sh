#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
if [[ ${1:-} != --skip-lean ]]; then bash ../proof.sh Coefficients |diff -u Coefficients.log -; fi
python -B checks.py |diff -u checks.log -
echo 'Continuum proper-time and conditional evidence checks passed'
