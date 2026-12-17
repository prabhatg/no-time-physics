#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 grid.sha256 follow.sha256 spread.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.cpp *.py "$d"
mkdir "$d/life"
cp life/{rates,cascade,low}.log "$d/life"
(cd "$d"
 for f in field patch;do g++ -O3 -std=c++17 -Wall -ffp-contract=off -fPIC -shared "$f.cpp" -o "$f.so";done
 app(){ python "$1.py" "$PWD/field.so" "$PWD/patch.so" >"$2.log"; }
 (app test grid; app rescue rescue) & j=$!
 app extend wide
 app spread spread
 app refine refine
 wait "$j"
 python check.py >check.log
 python figure.py >figure.svg
) & a=$!
if [[ "${1:-}" == --skip-lean ]];then
 echo 'Partial replay, Lean compilation skipped.'
else
 : "${MATHLIB_ROOT:?built Mathlib 4.19.0 required}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean --version
 lean -j2 Front.lean |diff -u Front.log -
fi
test "$(grep -h 'depends on axioms' Front.log */*.log |wc -l)" -eq 91
if grep -E 'warning:|error:|sorryAx' Front.log */*.log;then exit 1;fi
test "$(grep -h ' unsat$' check.log */check.log|wc -l)" -eq 38
test "$(grep -h ' sat$' check.log */check.log|wc -l)" -eq 22
for name in gauge records rival peak focus life;do bash "$name/replay.sh" "$@";done
wait "$a"
for file in grid.log paths.log stages.log wide.log spread.log refine.log rescue.log check.log figure.svg;do diff -q "$file" "$d/$file";done
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0255 replay passed ${1:-including Lean}"
