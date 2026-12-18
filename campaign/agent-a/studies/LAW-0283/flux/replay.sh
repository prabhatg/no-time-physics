#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256
for f in flux flat single;do python "$f.py" |diff -u "$f.log" -;done
if [[ ${1:-} != --skip-lean ]];then bash ../proof.sh Twist |diff -u Twist.log -;fi
echo 'Flat twist, formal loop expansion and finite-box normalization passed'
