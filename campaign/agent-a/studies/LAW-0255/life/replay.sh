#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
base="$PWD"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 LC_ALL=C
sha256sum -c freeze.sha256
sha256sum -c extended.sha256
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp -R *.py trace.cpp grid.log eos Life.lean "$work/"
cd "$work"
python shape.py
g++ -std=c++17 -shared -fPIC -O3 -ffp-contract=off -Wall flow.cpp -o life.so
python rates.py "$PWD/life.so"
python follow.py "$PWD/life.so" >follow.log
python check.py >check.log
for file in rates.log follow.log cross.log cascade.log low.log check.log flow.cpp;do
  diff -u "$base/$file" "$file"
done
if [[ ${1:-} != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j2 Life.lean >Life.log
 diff -u "$base/Life.log" Life.log
fi
echo 'life replay PASS'
