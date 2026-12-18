#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256 mixed.sha256
if [[ ${1:-} != --skip-lean ]]; then bash ../proof.sh Observer |diff -u Observer.log -;fi
python observer.py |diff -u observer.log -
echo 'Mixed blocked signs, distance and refresh exposure passed'
