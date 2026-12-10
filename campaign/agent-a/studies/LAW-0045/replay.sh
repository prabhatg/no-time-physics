#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum -c FROZEN.sha256
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
git clone -q -b main history.bundle "$tmp/history"
test "$(git -C "$tmp/history" rev-parse 'HEAD~1^{tree}')" = 779454f2bfdd5fc2531ff3c85570a9343454c6dd
test "$(git -C "$tmp/history" rev-parse 'HEAD^{tree}')" = 3bb72d23d3699b0626d58d56888c9aadcdb4468b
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
lean Routing.lean
z3 --version
z3 support.smt2 > "$tmp/check"
diff -u support.expected "$tmp/check"
sha256sum -c SHA256SUMS
echo "LAW-0045 clean replay passed"
