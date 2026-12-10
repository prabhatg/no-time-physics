#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum -c FROZEN.sha256
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
git clone -q -b main history.bundle "$tmp/history"
test "$(git -C "$tmp/history" rev-parse 'HEAD~1^{tree}')" = 0091c2b1d90bdc4a28d63ac6591b0ab2267583f9
test "$(git -C "$tmp/history" rev-parse 'HEAD^{tree}')" = 0f10e63cbc387bb370f9c56646bc27bbd88a0bc9
git -C "$tmp/history" ls-files | while read -r f;do cmp "$f" "$tmp/history/$f";done
python --version
python -c 'import numpy;print("NumPy",numpy.__version__)'
python predict.py
sha256sum -c FROZEN.sha256
python apparatus.py
python score.py
python audit_matrix.py
python figure.py
lean --version
lean Reunion.lean
z3 --version
z3 support.smt2 > "$tmp/check"
diff -u support.expected "$tmp/check"
sha256sum -c SHA256SUMS
echo "LAW-0040 clean replay passed"
