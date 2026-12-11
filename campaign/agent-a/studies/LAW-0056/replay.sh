#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum -c SHA256SUMS
python verify_history.py
python --version
python predict.py
sha256sum -c FROZEN.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python apparatus.py
sha256sum -c raw.sha256
python distributions.py
python layer.py
python precision.py > "$tmp/precision"
diff -u precision.txt "$tmp/precision"
cat precision.txt
python score.py > "$tmp/result"
diff -u summary.txt "$tmp/result"
cat summary.txt
python -B audit.py > "$tmp/audit"
diff -u audit.txt "$tmp/audit"
cat audit.txt
python figure.py
lean --version
lean Check.lean
z3 --version
z3 check.smt2 > "$tmp/proofs"
diff -u expected.txt "$tmp/proofs"
sha256sum -c SHA256SUMS
echo 'LAW-0056 clean replay passed'
