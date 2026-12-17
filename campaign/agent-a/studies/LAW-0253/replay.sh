#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 grid.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py trace.cpp "$d/"
cp -R eos "$d/"
(cd "$d"
 g++ -O3 -Wall -ffp-contract=off -std=c++17 -shared -fPIC trace.cpp -o trace.so
 python solve.py "$PWD/trace.so" >grid.log
 python stress.py "$PWD/trace.so" >stress.log
 python figure.py >figure.svg
) & a=$!
(cd "$d"; for f in bands certificate drift check;do python "$f.py" >"$f.log";done) & b=$!
if [[ "${1:-}" == --skip-lean ]];then
 echo 'Partial replay, Lean compilation skipped.'
else
 : "${MATHLIB_ROOT:?built Mathlib 4.19.0 required}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean --version
 lean -j2 Trace.lean |diff -u Trace.log -
fi
test "$(grep -c axioms Trace.log)" -eq 18
if grep -E 'warning:|error:|sorryAx' Trace.log;then exit 1;fi
test "$(grep -c ' unsat$' check.log)" -eq 9
test "$(grep -c ' sat$' check.log)" -eq 5
for name in kinetic records low pressure rival fourier;do bash "$name/replay.sh" "$@";done
wait "$a";wait "$b"
(cd "$d";python score.py >score.log)
for file in grid.log stress.log score.log path.csv figure.svg check.log drift.log bands.log certificate.log;do diff -q "$file" "$d/$file";done
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0253 replay passed ${1:-including Lean}"
