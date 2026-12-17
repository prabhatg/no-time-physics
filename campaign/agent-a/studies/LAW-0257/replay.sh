#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 extension.sha256 sheet.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.cpp *.py build.sh phase/{phase.py,area.cpp,initial.cpp} "$d"
cp phase/build.sh "$d/planes.sh"
(
 cd "$d"
 bash build.sh
 bash planes.sh
 python solve.py
 python library.py
 python windows.py
 python gravity.py >gravity.log
 python formation.py >formation.log
 python parity.py >parity.log
 python check.py >check.log
 python sheet.py >sheet.log
 python figure.py >figure.svg
) & a=$!
if [[ "${1:-}" == --skip-lean ]];then
 echo 'Partial replay, Lean compilation skipped.'
else
 : "${MATHLIB_ROOT:?built Mathlib 4.19.0 required}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean --version
 lean -j2 Cone.lean |diff -u Cone.log -
fi
test "$(grep -h 'axioms' *.log */*.log |wc -l)" -eq 129
if grep -E 'warning:|error:|sorryAx' *.log */*.log;then exit 1;fi
test "$(grep -h ' unsat$' *.log */*.log|wc -l)" -eq 60
test "$(grep -h ' sat$' *.log */*.log|wc -l)" -eq 28
for name in gauge deck records bath wall bias phase nuclear;do bash "$name/replay.sh" "$@";done
wait "$a"
for file in *.log figure.svg;do
 if [[ $file != Cone.log ]];then diff -q "$file" "$d/$file";fi
done
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0257 replay passed ${1:-including Lean}"
