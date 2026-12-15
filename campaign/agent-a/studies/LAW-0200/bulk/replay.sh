#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
lean Cone.lean|diff -u lean.log -
python calibrate.py |diff -u beta -
python speed.py |diff -u speed.log -
python guards.py |diff -u guards.log -
python running.py |diff -u running.csv -
python potential.py |diff -u potential.log -
python copies.py |diff -u copies.log -
cp score.py speed.log mesh.py big.csv cert.csv "$d"
(cd "$d";python score.py)|diff -u scores.csv -
for i in neutral weight localized; do diff -u "$i.csv" "$d/$i.csv";done
sub(){
  g++ -std=c++17 -O3 -ffp-contract=off -fno-fast-math "$1.cpp" -o "$d/$1"
  python "$2.py" mesh|"$d/$1"|diff -u "$1.csv" -
}
python compare.py |diff -u comparison.csv -
python difference.py |diff -u difference.log -
sub near near &
e=$!
sub rotate rotate &
f=$!
sub full full &
a=$!
sub big bigmesh &
b=$!
sub rays rays &
c=$!
python rays.py |diff -u rays.txt -
python large.py |diff -u big.txt -
python propose.py 2>"$d/proposal" |diff -u trials.txt -
bash check.sh "$d"|diff -u cert.csv -
wait "$a";wait "$b";wait "$c"
wait "$e";wait "$f"
ulimit -c 0
python mesh.py >"$d/mesh"
sed '1s/6364775/5364775/' "$d/mesh" >"$d/bad"
if "$d/check" <"$d/bad" >"$d/out" 2>"$d/errors";then exit 1;fi
grep -q 'Assertion' "$d/errors"
echo 'Verified 40 axial and 18 diagonal photon poles, 62 neutral roots, rejected a displaced root'
