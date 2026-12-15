#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
lean Induction.lean|diff -u lean.log -
python guards.py|diff -u guards.log -
python match.py|diff -u match.log -
python exclude.py|diff -u exclude.log -
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
python propose.py 2>"$d/debug"|diff -u trials.txt -
g++ -std=c++17 -O3 -ffp-contract=off -fno-fast-math verify.cpp -o "$d/check"
python mesh.py | "$d/check" |diff -u cert.csv -
cp score.py mesh.py cert.csv "$d"
(cd "$d";python score.py) |diff -u scores.csv -
diff -u neutral.csv "$d/neutral.csv"
# Move a reported photon outside the original bracket. A sign check must fail.
ulimit -c 0
python mesh.py >"$d/mesh"
sed '1s/4872259/3872259/' "$d/mesh" >"$d/bad"
if "$d/check" <"$d/bad" >"$d/out" 2>"$d/errors";then exit 1;fi
grep -q 'Assertion' "$d/errors"
echo 'Verified 114 transverse roots, 112 neutral poles, positive factors and all-eta exclusion.'
