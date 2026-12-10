#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum -c FROZEN.sha256
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
git clone -q -b main history.bundle "$tmp/history"
test "$(git -C "$tmp/history" rev-parse 'HEAD~1^{tree}')" = a759190446ae67c062e5ff43db11c6790a6e5625
test "$(git -C "$tmp/history" rev-parse 'HEAD^{tree}')" = c4dce262040e0791986fb799775d159413a5790b
git -C "$tmp/history" ls-files | while read -r f;do cmp "$f" "$tmp/history/$f";done
python --version
python predict.py
sha256sum -c FROZEN.sha256
python apparatus.py
python score.py
python audit.py
python figure.py
lean --version
lean Contact.lean
z3 --version
z3 buffer.smt2 > "$tmp/check"
diff -u buffer.expected "$tmp/check"
sha256sum -c SHA256SUMS
echo "LAW-0050 clean replay passed"
