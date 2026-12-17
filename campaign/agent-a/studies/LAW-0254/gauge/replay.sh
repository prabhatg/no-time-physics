#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 extension.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py line.cpp "$d"
(
 cd "$d"
 python passive.py
 for f in line passive;do
   g++ -Wall -O3 -std=c++17 -ffp-contract=off "$f.cpp" -o "$f"
   "./$f" >"$f.log"
 done
 for f in check bootstrap bog;do python "$f.py" >"$f.log";done
)
for f in passive.cpp line.log passive.log check.log bootstrap.log bog.log;do diff -q "$d/$f" "$f";done
if [[ "${1:-}" != '--skip-lean' ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j2 Line.lean |diff -u Line.log -
fi
test "$(grep -c 'axioms' Line.log)" -eq 12
! grep -E 'warning:|error:|sorryAx' Line.log
echo "Gauge startup, dissipation, enclosure and hard modes verified"
