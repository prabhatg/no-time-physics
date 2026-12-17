#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c MANIFEST.sha256 --quiet
for s in freeze cosmic stronger cut flavor event efficiency; do sha256sum -c "$s.sha256"; done
src=$PWD
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp -r . "$d/test"
cd "$d/test"
rm jets.csv
for f in critical chart cut metrics flavor cosmic event; do
 python "$f.py" >"$f.new"
 diff -u "$f.log" "$f.new"
 echo "VERIFIED $f"
done
cmp jets.csv "$src/jets.csv"
lean Event.lean |diff -u Event.log -
test "$(wc -l <Event.log)" -eq 9
! grep -Eq "sorryAx|ofReduceBool|native" Event.log
lean Gravity.lean |diff -u Gravity.log -
test "$(wc -l <Gravity.log)" -eq 26
! grep -Eq 'sorryAx|ofReduceBool|native' Gravity.log
for folder in formal data adjoint; do bash "$folder/replay.sh"; done
echo 'VERIFIED LAW-0163, 49 Lean statements, 24 Z3 calls, rational and two-prime certificates. Full E8 dimension and physical embedding unresolved.'
