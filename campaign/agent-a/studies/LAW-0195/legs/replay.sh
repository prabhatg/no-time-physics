#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
ulimit -c 0
sha256sum -c freeze.sha256 source.sha256 transfer.sha256
lean Guard.lean|diff -u Guard.log -
python weak.py|diff -u weak.log -
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -std=c++17 -O3 -ffp-contract=off solve.cpp -o "$tmp/solve"
g++ -std=c++17 -O3 check.cpp -o "$tmp/check"
python run.py "$tmp/solve" "$tmp/check" |diff -u levels.txt -
python score.py|diff -u scores.csv -
python source.py|diff -u source.csv -
python ../volume/score.py scores.csv|diff -u rescore.csv -
python ../volume/check.py scores.csv rescore.csv
python ../volume/diagnostics.py scores.csv rescore.csv|diff -u diagnostics.csv -
python ../volume/ruler.py scores.csv rescore.csv|diff -u ruler.csv -
python summary.py|diff -u summary.log -
args=$(python grid.py 8 16 2 1 2)
echo "$args" | "$tmp/solve" >"$tmp/proof" 2>/dev/null
# Flip a used component at the last photon triple, i=0 (smaller representative).
python - "$tmp/proof" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1])
x=bytearray(p.read_bytes());x[-128:-120]=(1).to_bytes(8,sys.byteorder)
p.write_bytes(x)
PY
if "$tmp/check" $args <"$tmp/proof" >/dev/null 2>"$tmp/why";then exit 1;fi
grep -q rejected "$tmp/why"
echo 'Checked 64 score rows, weak bounds and altered witness rejection'
cat summary.log
sed 's/baseeps=100/baseeps=15/' check.cpp >"$tmp/tight.cpp"
g++ -std=c++17 -O3 -I. "$tmp/tight.cpp" -o "$tmp/tight"
python tight.py "$tmp/solve" "$tmp/tight"|diff -u tight.log -
cat tight.log
