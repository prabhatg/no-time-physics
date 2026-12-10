#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum -c FROZEN.sha256
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python verify_history.py
python --version
python predict.py
sha256sum -c FROZEN.sha256
python apparatus.py
python score.py
python audit.py
python figure.py
lean --version
lean Pull.lean
z3 --version
z3 pull.smt2 > "$tmp/check"
diff -u pull.expected "$tmp/check"
sha256sum -c SHA256SUMS
echo "LAW-0052 clean replay passed"
