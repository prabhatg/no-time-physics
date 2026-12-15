#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256 refine.sha256 large.sha256 momentum.sha256
lean Pole.lean |diff -u Pole.log -
python guard.py |diff -u guard.log -
w=$(mktemp -d)
trap 'rm -rf "$w"' EXIT
python propose.py >"$w/roots" 2>"$w/explore"
cmp "$w/roots" roots.jsonl
python verify.py >"$w/small"
cmp "$w/small" verified.txt
bash big.sh >"$w/check"
cmp "$w/check" big.txt
python score.py |diff -u scores.csv -
cat scores.csv
python - <<'PY'
from verify import row
import json
r=json.loads(open('roots.jsonl').readline())
r[5]=r[6]-1
try:row(*r)
except AssertionError:print('Rejected over-tightened neutral lower bound')
else:raise AssertionError
PY
echo 'Verified the common Maxwell and neutral spectral comparisons'
