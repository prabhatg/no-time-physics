#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
if [[ ${1:-} != --skip-lean ]]; then bash ../proof.sh Scale |diff -u Scale.log -;fi
python -B match.py |diff -u match.log -
echo 'Projected connection, cosmic scale and detector checks passed'
