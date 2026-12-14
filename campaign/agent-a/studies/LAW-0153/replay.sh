#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
input=""
if [[ $# -gt 0 ]]; then input=$(realpath "$1"); fi
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256 --quiet
src=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -r . "$tmp/work"
cd "$tmp/work"
sha256sum -c freeze.sha256
if [[ -n $input ]]; then
 python extract.py "$input"
 cmp charges.csv "$src/charges.csv"
 python raw.py "$input" | diff -u raw.log -
 cmp inputs.csv "$src/inputs.csv"
 cmp actions.json "$src/actions.json"
 sms="$input/sms202.m"
 if [[ ! -f $sms ]]; then gzip -dc "$sms.gz" > ../sms202.m; sms="$tmp/sms202.m"; fi
 python physical/descent.py "$sms" "$input/symmlst.txt" | diff -u physical/descent.log -
 echo 'VERIFIED Oxford source hashes, rows, actions and catalogue'
else
 echo 'CONDITIONAL pinned input mode, use source mode to verify extraction'
fi
for step in paths koszul audit tetra decide; do
 python "$step.py" | diff -u "$step.log" -
 echo VERIFIED "$step"
done
for f in rows patterns paths supports cut singlets theorem decision; do cmp "$f.csv" "$src/$f.csv"; done
python physical/descent.py | diff -u physical/descent.log -
lean Obstruction.lean | diff -u Obstruction.log -
bash independent/replay.sh
echo 'VERIFIED LAW-0153 tables, independent support and descent audits, Lean and Z3 replay'
