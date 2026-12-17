#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 LC_ALL=C
sha256sum --quiet -c freeze.sha256 extension.sha256 slope.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py *.cpp build.sh "$d"
(cd "$d"
 bash build.sh
 python phase.py >table.log
 python balance.py >balance.log
 python slope.py >slope.log
 python check.py >check.log
)
for f in table path balance balanced slope check;do diff -q "$f.log" "$d/$f.log";done
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Phase.lean |diff -u Phase.log -
fi
test "$(grep -c axioms Phase.log)" -eq 10
if grep -E 'warning:|error:|sorryAx' Phase.log;then exit 1;fi
echo 'Phase, equal-energy root and pressure slope verified'
