#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 primary.sha256 held.sha256 response.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.cpp *.py "$d"
cp -R eos "$d"
(cd "$d"
 for f in field trace;do g++ -O3 -std=c++17 -Wall -ffp-contract=off -fPIC -shared "$f.cpp" -o "$f.so";done
 python run.py "$PWD/field.so" >grid.log
 python follow.py "$PWD/field.so" >follow.log
 python held.py "$PWD/field.so" >held.log
 python late.py "$PWD/field.so" >rapid.log
 python branch.py "$PWD/trace.so" >branch.log
 python spectrum.py "$PWD/field.so" >spectrum.log
 python check.py >check.log
 python period.py >period.log
 python figure.py >figure.svg
) & a=$!
if [[ "${1:-}" == --skip-lean ]];then
 echo 'Partial replay, Lean compilation skipped.'
else
 : "${MATHLIB_ROOT:?built Mathlib 4.19.0 required}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean --version
 lean -j2 Return.lean |diff -u Return.log -
fi
test "$(grep -c axioms Return.log)" -eq 21
if grep -E 'warning:|error:|sorryAx' Return.log;then exit 1;fi
test "$(grep -c ' unsat$' check.log)" -eq 8
test "$(grep -c ' sat$' check.log)" -eq 5
for name in pulse gauge hard rival records;do bash "$name/replay.sh" "$@";done
wait "$a"
for file in grid.log path.csv plane.csv follow.log late.csv held.log rapid.csv rapid.log branch.log cold.log spectrum.log check.log period.log figure.svg;do diff -q "$file" "$d/$file";done
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0254 replay passed ${1:-including Lean}"
