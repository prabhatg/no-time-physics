#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if [[ ${1:-} != --skip-lean ]];then bash ../proof.sh Stability |diff -u Stability.log -;fi
python check.py |diff -u check.log -
echo "Mean retarded chain stability, plain-link counterexample and mass tests passed"
