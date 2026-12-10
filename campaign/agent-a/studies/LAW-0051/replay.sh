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
lean Heat.lean
z3 --version
z3 heat.smt2 > "$tmp/check"
diff -u heat.expected "$tmp/check"
sha256sum -c SHA256SUMS
echo "LAW-0051 clean replay passed"
