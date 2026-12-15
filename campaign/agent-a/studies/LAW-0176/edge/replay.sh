#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 LC_ALL=C
sha256sum -c protocol.sha256 filter.sha256
lean Edge.lean |diff -u EdgeProof.log -
test "$(wc -l <EdgeProof.log)" -eq 10
if grep -Eq 'sorryAx|ofReduceBool|native' EdgeProof.log; then exit 1;fi
python edge.py |diff -u edge.log -
if [[ "${SEARCH176:-0}" == "1" ]];then
  python search.py |diff -u search.log -
  bin=$(mktemp)
  trap 'rm -f "$bin"' EXIT
  g++ -O3 -std=c++17 search.cpp -o "$bin"
  "$bin"|diff -u search2.log -
fi
echo "VERIFIED 10 Lean reductions, 6 Z3 exclusions and 2 controls, flux rivals and 12 heat tests"
