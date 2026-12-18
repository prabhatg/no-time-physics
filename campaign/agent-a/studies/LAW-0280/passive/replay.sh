#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
if [[ ${1:-} != --skip-lean ]];then bash ../proof.sh Work |diff -u Work.log -;fi
python -B work.py |diff -u kicks.log -
echo 'Ground work, paired pump and strobe countermodels passed'
