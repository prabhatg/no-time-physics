#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c MANIFEST.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py *.lean *.smt2 *.md *.txt *.sha256 verify.sh "$tmp/"
cd "$tmp"
python3 predict.py >locked.json
sha256sum -c frozen.sha256
python3 propagate.py >direct.json
python3 read.py >readings.json
python3 check.py >score.log
python3 band.py >band-lock.json
sha256sum -c second.sha256
python3 chain.py >chains.json
python3 bandscore.py >band.log
python3 transfer.py >transport-lock.json
sha256sum -c third.sha256
python3 rail.py >rail.json
python3 audit.py >audit.log
python3 plot.py >comparison.svg
"${LEAN:-lean}" Reader.lean
python3 verify_z3.py >solver.log
sha256sum -c MANIFEST.sha256
