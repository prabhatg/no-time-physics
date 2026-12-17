#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 extension.sha256 closure.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.cpp *.py build.sh "$d"
cp -r shell "$d"
(
 cd "$d"
 python makecube.py
 python low.py
 bash build.sh
 python plane.py > /dev/null
 python extra.py > /dev/null
 python forward.py > /dev/null
 python -c 'import other;other.run((24,(256,384,.01,.04,4,1,48)))'
 python fingerprints.py >arrays.log
 python score.py
 python twist.py >twist.log
 python directions.py >directions.log
 python check.py >check.log
 python figure.py >figure.svg
) & a=$!
if [[ "${1:-}" == --skip-lean ]];then
 echo 'Partial replay, Lean compilation skipped.'
else
 : "${MATHLIB_ROOT:?built Mathlib 4.19.0 required}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean --version
 lean -j2 Volume.lean |diff -u Volume.log -
fi
test "$(grep -h 'depends on axioms' Volume.log */*.log |wc -l)" -eq 102
if grep -E 'warning:|error:|sorryAx' Volume.log */*.log;then exit 1;fi
test "$(grep -h ' unsat$' check.log */check.log|wc -l)" -eq 36
test "$(grep -h ' sat$' check.log */check.log|wc -l)" -eq 20
for name in source records ray shell walls kinetic;do bash "$name/replay.sh" "$@";done
wait "$a"
for file in cube.cpp lowinitial.cpp lowarea.cpp other.py sense.cpp arrays.log table.log tent.log closure.log impulse.log directions.log twist.log check.log figure.svg;do diff -q "$file" "$d/$file";done
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0256 replay passed ${1:-including Lean}"
