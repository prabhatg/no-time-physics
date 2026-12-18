#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
if [[ ${1:-} != --skip-lean ]];then bash ../proof.sh Front | diff -u Front.log -;fi
python -B check.py |diff -u check.log -
echo 'Retarded scalar front and finite-bias bounds verified'
