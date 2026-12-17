#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256 winding.sha256 b.sha256
if [[ -e ../../LAW-0194/recoil/scores.csv ]];then cmp inputs.csv ../../LAW-0194/recoil/scores.csv;fi
lean Weak.lean|diff -u Weak.log -
python guard.py|diff -u guard.log -
python envelope.py|diff -u envelope.csv -
python score.py inputs.csv|diff -u rescore.csv -
python check.py inputs.csv rescore.csv
python diagnostics.py inputs.csv rescore.csv|diff -u diagnostics.csv -
python ruler.py inputs.csv rescore.csv|diff -u ruler.csv -
python bcheck.py|diff -u bcheck.csv -
python winding.py|diff -u winding.log -
python summary.py|diff -u summary.log -
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sed '2s/,[0-9]*,[0-9]*$/,281977123088,281977123089/' rescore.csv >"$tmp/corrupt"
if python check.py inputs.csv "$tmp/corrupt" >"$tmp/log" 2>&1;then exit 1;fi
grep -q AssertionError "$tmp/log"
echo 'Rejected shortened moving bracket. Verified volume audit.'
