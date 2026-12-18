#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 design.sha256 extension.sha256 single.sha256
test "$(grep -hE 'depends on axioms|does not depend on any axioms' *.log */*.log|wc -l)" -eq 53
if grep -E 'sorryAx|lean:[0-9]+:[0-9]+: (warning|error)' *.log */*.log;then exit 1;fi
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for f in direct chord positivity twist;do bash "$f/replay.sh" "$@";done
g++ -std=c++17 -O3 block.cpp -o "$tmp/block"
"$tmp/block" >"$tmp/contraction"
python joint.py "$tmp/contraction" "$tmp/pairs" |diff -u joint.log -
cmp "$tmp/pairs" pairs.txt
python modes.py "$tmp/pairs" "$tmp/Gram.lean"|diff -u modes.log -
cmp "$tmp/Gram.lean" Gram.lean
python gates.py|diff -u gates.log -
python plot.py|diff -u signs.svg -
if [[ ${1:-} != --skip-lean ]];then
  for f in Core Gram;do bash proof.sh "$f"|diff -u "$f.log" -;done
fi
echo 'Signed contractions, reflected forms, longitudinal modes, twist and calibration passed'
test "$(grep -hE ' unsat$' *.log */*.log|wc -l)" -eq 30
test "$(grep -hE ' sat$' *.log */*.log|wc -l)" -eq 17
grep -hE ' (un)?sat$' *.log */*.log|awk '{print $NF}'|sort|uniq -c
