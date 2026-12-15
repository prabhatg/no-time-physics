#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c freeze.sha256 inputs.sha256 extension.sha256
lean Network.lean|diff -u lean.log -
python guards.py|diff -u guards.log -
python ruler.py|diff -u ruler.log -
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py "$d"
(cd "$d"; python network.py)|diff -u network.log -
diff -u witness.json "$d/witness.json"
python verify.py|diff -u verify.log -
python cost.py|diff -u cost.log -
sed -i '0,/"edges": 474/s//"edges": 475/' "$d/witness.json"
if (cd "$d" && python verify.py >out 2>err); then exit 1;fi
grep -q 'AssertionError' "$d/err"
echo 'Verified causal network and 422159 directed pairs, rejected an added cover'
sha256sum --quiet -c bridge.sha256
lean Bridge.lean | diff -u bridge-lean.log -
python bound.py | diff -u bound.log -
python certify.py | diff -u certify.log -
python read.py | diff -u read.log -
echo 'Verified spectral bridge, reading costs, height and timing witnesses'
python rank.py | diff -u rank.log -
