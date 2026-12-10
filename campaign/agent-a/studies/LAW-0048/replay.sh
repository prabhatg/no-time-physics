#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum -c FROZEN.sha256
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
git clone -q -b main history.bundle "$tmp/history"
test "$(git -C "$tmp/history" rev-parse 'HEAD~1^{tree}')" = 62fd98c06f4d654a1ae74077a1b481935af28cea
test "$(git -C "$tmp/history" rev-parse 'HEAD^{tree}')" = 2a6cf9cecb1b94c5a9bf72e5b5464b89ff824ed4
git -C "$tmp/history" ls-files | while read -r f;do cmp "$f" "$tmp/history/$f";done
python --version
python predict.py
sha256sum -c FROZEN.sha256
python apparatus.py
python score.py
python audit.py
python figure.py
lean --version
lean Transverse.lean
z3 --version
z3 support.smt2 > "$tmp/check"
diff -u support.expected "$tmp/check"
sha256sum -c SHA256SUMS
echo "LAW-0048 clean replay passed"
