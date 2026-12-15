#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum -c protocol.sha256 repair.sha256
lean Loops.lean |diff -u Loops.log -
test "$(wc -l <Loops.log)" -eq 8
if grep -Eq 'sorryAx|ofReduceBool|native' Loops.log; then exit 1;fi
src=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp ./*.py "$tmp"
cd "$tmp"
for file in triality repair character;do
 python "$file.py" |diff -u "$src/$file.log" -
done
cmp "$src/orders.dat" orders.dat
cmp "$src/repair.dat" repair.dat
echo 'VERIFIED SU(3) strong-coupling challenge, 8 Lean, 5 Z3 exclusions and 1 witness'
