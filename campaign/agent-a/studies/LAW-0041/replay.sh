#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum -c FROZEN.sha256
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
git clone -q -b main history.bundle "$tmp/history"
test "$(git -C "$tmp/history" rev-parse 'HEAD~1^{tree}')" = d0d6baf509db976221af6316695b1f4a37f789c3
test "$(git -C "$tmp/history" rev-parse 'HEAD^{tree}')" = 4c325fca2a6cbff57f38b57b54be2e3cbddaedca
git -C "$tmp/history" ls-files | while read -r f;do cmp "$f" "$tmp/history/$f";done
python --version
python -c 'import numpy;print("NumPy",numpy.__version__)'
python predict.py
sha256sum -c FROZEN.sha256
python bench.py
python check.py
python matrix.py
python figure.py
lean --version
lean Stage.lean
z3 --version
z3 calibration.smt2 > "$tmp/check"
diff -u calibration.expected "$tmp/check"
sha256sum -c SHA256SUMS
echo "LAW-0041 clean replay passed"
