#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum -c FROZEN.sha256
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
git clone -q -b main history.bundle "$tmp/history"
test "$(git -C "$tmp/history" rev-parse 'HEAD~1^{tree}')" = 27fa6d73d57c05585ad582f30bbeba0e836b65a7
test "$(git -C "$tmp/history" rev-parse 'HEAD^{tree}')" = c9491a225d95a5ec5323bd6c622e05c5bac4ce8e
git -C "$tmp/history" ls-files | while read -r f;do cmp "$f" "$tmp/history/$f";done
python --version
python -c 'import numpy;print("NumPy",numpy.__version__)'
python predict.py
sha256sum -c FROZEN.sha256
python apparatus.py
python score.py
python audit.py
python figure.py
lean --version
lean Crossing.lean
z3 --version
z3 support.smt2 > "$tmp/check"
diff -u support.expected "$tmp/check"
sha256sum -c SHA256SUMS
echo "LAW-0046 clean replay passed"
