#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
unset PYTHONOPTIMIZE
sha256sum -c protocol.sha256 extension.sha256
lean Charges.lean | diff -u Charges.log -
test "$(wc -l <Charges.log)" -eq 15
if grep -Eq 'sorryAx|ofReduceBool|native' Charges.log;then exit 1;fi
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
src=$PWD
(cd "$tmp" && python "$src/audit.py" >audit.log)
for file in audit.log solutions0.dat solutions1.dat multi.dat;do cmp "$tmp/$file" "$file";done
python attack.py |diff -u attack.log -
python cert.py |diff -u cert.log -
echo 'VERIFIED 15 Lean results, 14 Z3 exclusions including enumeration completion, 2 controls, 1790 models'
