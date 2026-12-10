#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum -c FROZEN.sha256
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
git clone -q -b main history.bundle "$tmp/history"
test "$(git -C "$tmp/history" rev-parse 'HEAD~1^{tree}')" = fb96386b6eb858f58fe4dfbef1993cfd1a3780b2
test "$(git -C "$tmp/history" rev-parse 'HEAD^{tree}')" = 64398b92bef9f1a2db983e72a6eae35d8ae4716a
git -C "$tmp/history" ls-files | while read -r f;do cmp "$f" "$tmp/history/$f";done
python --version
python -c 'import numpy;print("NumPy",numpy.__version__)'
python predict.py
sha256sum -c FROZEN.sha256
python apparatus.py
python score.py
python permutation_audit.py
python figure.py
lean --version
lean Witness.lean
z3 --version
z3 support.smt2 > "$tmp/check"
diff -u support.expected "$tmp/check"
sha256sum -c SHA256SUMS
echo "LAW-0042 clean replay passed"
