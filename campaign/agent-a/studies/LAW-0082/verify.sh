#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c MANIFEST.sha256
src=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py *.md *.lean *.smt2 *.sha256 "$tmp"
cd "$tmp"
python3 predict.py > forecast.json
sha256sum -c frozen.sha256
python3 score.py > score.json
sha256sum -c data.sha256
python3 repair.py > diagnostic.log
python3 issue.py > predictions.json
sha256sum -c second.sha256
python3 test_bridge.py > second-score.json
sha256sum -c third.sha256
python3 sharp_score.py > sharp-score.json
python3 audit.py > audit.log
python3 plot.py > sharp.svg
for f in score.json records.json diagnostic.log sharp-score.json sharp-records.json audit.log sharp.svg; do cmp "$f" "$src/$f"; done
python3 -c 'import json; assert len(json.load(open("score.json"))["fail"])==120; assert all(not json.load(open(k))["fail"] for k in ("sharp-score.json","second-score.json"))'
"${LEAN:-lean}" Sharp.lean
python3 verify_z3.py
echo 'LAW-0082 replayed all three registrations, original failures, proof checks and probability hashes.'
