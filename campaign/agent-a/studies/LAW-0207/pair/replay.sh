#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
# Restore the original trailing space for the pre-score hash only.
sed "3s/$/ /" plan.md | sha256sum | cut -d" " -f1 | diff -u <(head -1 freeze.sha256|cut -d" " -f1) -
tail -n +2 freeze.sha256 |sha256sum --quiet -c -
for v in elastic counter;do sha256sum --quiet -c "$v.sha256";done
lean Cross.lean |diff -u lean.log -
python algebra.py |diff -u algebra.log -
python spin.py |diff -u spin.log -
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python response.py 10 2 > "$tmp/a" & p=$!
python response.py 10 4 > "$tmp/b" & q=$!
(python response.py 14 |diff -u r14.log -) & r=$!
python box.py |diff -u box.log -
python response.py 6 |diff -u r6.log -
python elastic.py |diff -u elastic.log -
wait "$p"; wait "$q"; wait "$r"
{ cat "$tmp/a"; tail -n +2 "$tmp/b"; } |diff -u r10.log -
python counter.py |diff -u counter.log -
echo "Verified finite residues, threshold crossed kernel, two-vector sensitivity and elastic cut"
