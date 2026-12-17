#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 opening.sha256 combined.sha256 band.sha256 inverse.sha256 leak.sha256 return.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py "$d"
cp -r bridge "$d/"
bash burst/replay.sh "$@" >"$d/burst.out" & bp=$!
(
 cd "$d"
 python pivot.py >pivot.log
 python pivot.py --blocked >blocked.log
 python check.py >check.log
 python stress.py >stress.log
 python return.py >return.log
) & a=$!
(
 cd "$d"
 for f in cases trial band controls inverse leak;do python "$f.py" >"$f.log";done
 python figure.py >figure.svg
) & b=$!
if [[ "${1:-}" == --skip-lean ]];then
 echo 'Partial replay, Lean compilation skipped.'
else
 : "${MATHLIB_ROOT:?built Mathlib 4.19.0 required}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean --version
 lean -j2 Release.lean |diff -u Release.log -
fi
test "$(grep -h 'axioms' *.log */*.log |wc -l)" -eq 96
if grep -E 'warning:|error:|sorryAx' *.log */*.log;then exit 1;fi
test "$(grep -h ' unsat$' *.log */*.log|wc -l)" -eq 52
test "$(grep -h ' sat$' *.log */*.log|wc -l)" -eq 35
for name in bridge screen chiral quality spin;do bash "$name/replay.sh" "$@";done
wait "$bp"
cat "$d/burst.out"
wait "$a"
wait "$b"
for file in *.log *.dat figure.svg;do
 if [[ $file != Release.log ]];then diff -q "$file" "$d/$file";fi
done
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0260 replay passed ${1:-including Lean}"
