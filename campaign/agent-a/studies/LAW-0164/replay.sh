#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c MANIFEST.sha256 --quiet
for p in freeze rival thermal mixture dilaton; do sha256sum -c "$p.sha256"; done
src=$PWD
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp -r . "$work/test"
cd "$work/test"
rm threshold.csv force.svg
for study in color jump tests mix dilaton; do
 python "$study.py" >"$study.new"
 diff -u "$study.log" "$study.new"
 echo "VERIFIED $study"
done
cmp threshold.csv "$src/threshold.csv"
for study in hidden loops force; do bash "$study/replay.sh"; done
python figure.py
cmp force.svg "$src/force.svg"
lean Check.lean |diff -u Check.log -
test "$(wc -l <Check.log)" -eq 17
! grep -Eq 'sorryAx|ofReduceBool|native' Check.log
echo 'VERIFIED LAW-0164. 17 Lean statements, 24 Z3 checks, exact bounds and tests at 10009 and 10039. Full matching and physical vacuum unresolved.'
