#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum -c FROZEN.sha256
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
git clone -q -b main history.bundle "$tmp/history"
test "$(git -C "$tmp/history" rev-parse 'HEAD~1^{tree}')" = 2078218b83392be31585190becaf5aba8ec25c00
test "$(git -C "$tmp/history" rev-parse 'HEAD^{tree}')" = da54d7b0132f8a8d05a368748d19e2c3ccc6cd6a
git -C "$tmp/history" ls-files | while read -r f;do cmp "$f" "$tmp/history/$f";done
python --version
python predict.py
sha256sum -c FROZEN.sha256
python apparatus.py
python score.py
python audit.py
python figure.py
lean --version
lean Junction.lean
z3 --version
z3 support.smt2 > "$tmp/check"
diff -u support.expected "$tmp/check"
sha256sum -c SHA256SUMS
echo "LAW-0049 clean replay passed"
