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
python3 plan.py > predicted.json
sha256sum -c frozen.sha256
if python3 -c "from issuer import run;from plan import cases;run(cases()[0])" 2> stop; then exit 1; fi
grep -F 'array_equal(k[idx],k)' stop
grep -F 'AssertionError' stop
sed 's/array_equal(k\[idx\],k)/array_equal(k[idx][idx],k)/' issuer.py | cmp - corrected.py
sha256sum -c fix.sha256
python3 score.py > score.json
python3 second.py > second.json
sha256sum -c refreeze.sha256
python3 joint.py > joint-score.json
python3 tomography.py > tomography.json
sha256sum -c third.sha256
python3 challenge.py
python3 summary.py > summary.log
python3 ledger.py > ledger.log
python3 plot.py > split.svg
for f in summary.log ledger.log challenge.json split.svg; do cmp "$f" "$src/$f"; done
python3 -c 'import json; assert not any(json.load(open(p))["fail"] for p in ["score.json","joint-score.json"])'
"${LEAN:-lean}" Transfer.lean
python3 verify_z3.py
echo "LAW-0081 verified all three freezes, stopped execution, forecasts, data and formal checks."
