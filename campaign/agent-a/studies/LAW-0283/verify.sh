#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 design.sha256 extension.sha256 fourth.sha256
test "$(grep -hE 'depends on axioms|does not depend on any axioms' *.log */*.log|wc -l)" -eq 51
if grep -E 'sorryAx|lean:[0-9]+:[0-9]+: (warning|error)' *.log */*.log;then exit 1;fi
if [[ ${1:-} != --skip-lean ]];then bash proof.sh Core |diff -u Core.log -;fi
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python graphs.py |diff -u counts.log -
g++ -std=c++17 -O3 block.cpp -o "$tmp/block"
"$tmp/block" <counts.log |diff -u block.log -
python ensemble.py|diff -u ensemble.log -
python matrix.py "$tmp/site-blocks.txt"|diff -u matrix.log -
cmp "$tmp/site-blocks.txt" site-blocks.txt
python gates.py|diff -u gates.log -
python plot.py |diff -u shear.svg -
echo 'Exact closed and defect contractions, site tensors, interpolation, time and distance tests passed'
for f in holes saturation loops compass flux odd uv;do bash "$f/replay.sh" "$@";done
test "$(grep -hE ' unsat$' *.log */*.log|wc -l)" -eq 21
test "$(grep -hE ' sat$' *.log */*.log|wc -l)" -eq 12
grep -hE ' (un)?sat$' *.log */*.log|awk '{print $NF}'|sort|uniq -c
