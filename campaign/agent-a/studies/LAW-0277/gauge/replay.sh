#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
if [[ ${1:-} != --skip-lean ]];then bash ../proof.sh Gauss | diff -u Gauss.log -;fi
python modes.py | diff -u modes.log -
echo 'Maxwell neutralization and longitudinal roots passed'
