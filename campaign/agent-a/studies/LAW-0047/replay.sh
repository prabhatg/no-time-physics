#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum -c FROZEN.sha256
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
git clone -q -b main history.bundle "$tmp/history"
test "$(git -C "$tmp/history" rev-parse 'HEAD~1^{tree}')" = 466d0f2bc79c051b7eab39f6d425c47c6fe1f713
test "$(git -C "$tmp/history" rev-parse 'HEAD^{tree}')" = 952730fc940ff4cd591e8165d3e124bbc52138b7
git -C "$tmp/history" ls-files | while read -r f;do cmp "$f" "$tmp/history/$f";done
python --version
python predict.py
sha256sum -c FROZEN.sha256
python apparatus.py
python score.py
python audit.py
python balance.py
python figure.py
lean --version
lean Ports.lean
z3 --version
z3 support.smt2 > "$tmp/check"
diff -u support.expected "$tmp/check"
sha256sum -c SHA256SUMS
echo "LAW-0047 clean replay passed"
