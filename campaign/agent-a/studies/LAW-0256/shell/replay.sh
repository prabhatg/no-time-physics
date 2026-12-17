#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
sha256sum --quiet -c freeze.sha256 extension.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.cpp *.py "$d"
(cd "$d";g++ -std=c++17 -ffp-contract=off -O3 -Wall -shared -fPIC shell.cpp -o shell.so
for a in test second high check;do python "$a.py" >"$a.log"; done)
for a in test second high check;do diff -q "$a.log" "$d/$a.log";done
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Shell.lean |diff -u Shell.log -
fi
echo 'Calibrated incoming shell verified'
