#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 added.sha256 continuous.sha256 stronger.sha256 scale.sha256
if [[ "${1:-}" == "--skip-lean" ]];then
 echo "PARTIAL replay. Skipping Lean compilation."
else
 : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
 lean --version
 for i in Screen;do lean "$i.lean" | diff -u "$i.log" -;done
fi
test "$(grep -h 'axioms' Screen.log|wc -l)" -eq 18
if grep -E 'sorryAx|error:' Screen.log;then exit 1;fi
for f in checks fold jacobian strengthen scale; do
 python "$f.py" | diff -u "$f.log" -
 echo "Verified $f"
done
temp=$(mktemp)
trap 'rm -f "$temp"' EXIT
python star.py "$temp" | diff -u star.log -
cmp "$temp" branch.csv
echo "Verified finite bodies and held-out radii"
python figure.py|diff -u figure.svg -
for d in deform envelope escape matter null records windows;do bash "$d/replay.sh";done
echo "LAW-0235 replay passed ${1:-including Lean}"
