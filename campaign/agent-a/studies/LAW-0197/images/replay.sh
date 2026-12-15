#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256 prior.sha256 refinement.sha256
lean Tube.lean|diff -u lean.log -
python guard.py|diff -u guard.log -
python partition.py|diff -u partition.log -
python domain.py 16|diff -u domain.log -
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
g++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off check.cpp -o "$work/check"
for l in 384 512 768 0;do
    python grid.py "$l" | "$work/check"
done > "$work/live"
diff -u moments.txt "$work/live"
python score.py|diff -u scores.txt -
# The false omission of all moving response must violate the interval checks.
sed 's/^0 \([0-9]* [0-9]*\) .*/0 \1 0 0/' moments.txt >"$work/moments.txt"
cp prior.txt "$work/"
here=$PWD
if (cd "$work";python "$here/score.py") >"$work/err" 2>&1;then exit 1;fi
grep -q 'AssertionError' "$work/err"
echo "Verified lattice recoil image corrections and rejected an erased response"
