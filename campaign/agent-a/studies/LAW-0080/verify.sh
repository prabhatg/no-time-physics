#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c MANIFEST.sha256
src=$PWD
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
cp *.py *.md *.sha256 *.lean *.smt2 "$temp"
cd "$temp"
python3 forecast.py > predictions.json
sha256sum -c frozen.sha256
if python3 first.py 2> failure; then echo "Expected original failure"; exit 1; fi
sed 's|.*/first.py|first.py|' failure > first.log
python3 score.py > score.json
python3 second.py > second.json
sha256sum -c second.sha256
python3 directed.py > directed.log
python3 audit.py > audit.log
python3 plot.py > comparison.svg
for file in directed.json directed.log audit.log comparison.svg; do cmp "$file" "$src/$file"; done
"${LEAN:-lean}" Context.lean
python3 verify_z3.py
echo 'LAW-0080 verified, including original failed check.'
