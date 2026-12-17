#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 grid.sha256 lock.sha256 followup.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py plasma.cpp lock.cpp tail.cpp "$d/"
cp -R eos "$d/"
(
 cd "$d"
 python section.py
 python integrate.py
 for src in plasma section lock integrate tail;do
   g++ -O3 -ffp-contract=off -std=c++17 -shared -fPIC -Wall "$src.cpp" -o "$src.so"
 done
)
diff -q section.cpp "$d/section.cpp"
diff -q integrate.cpp "$d/integrate.cpp"
(cd "$d"; python plasma.py ./plasma.so >plasma.log) &
a=$!
(cd "$d"; mkdir slice; cd slice; python ../plasma.py ../section.so >../section.log) &
b=$!
(cd "$d"; python lock.py ./lock.so >lock.log; python measures.py ./integrate.so >measures.log; python figure.py >figure.svg) &
c=$!
(cd "$d/eos";PYTHONPATH=. python ../impulse.py ../tail.so >../impulse.log) &
e=$!
if [[ "${1:-}" == --skip-lean ]];then
 echo 'Partial replay, Lean compilation skipped.'
else
 : "${MATHLIB_ROOT:?built Mathlib 4.19.0 required}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean --version
 lean -j2 Carrier.lean |diff -u Carrier.log -
fi
test "$(grep -c axioms Carrier.log)" -eq 20
if grep -E 'warning:|error:|sorryAx' Carrier.log;then exit 1;fi
test "$(grep -c ' unsat$' check.log)" -eq 12
test "$(grep -c ' sat$' check.log)" -eq 4
for name in rival records primordial;do bash "$name/replay.sh" "$@";done
for id in "$a" "$b" "$c" "$e";do wait "$id";done
(cd "$d"; python check.py >check.log)
for file in plasma.log paths.csv section.log lock.log measures.log impulse.log check.log figure.svg;do diff -q "$file" "$d/$file";done
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0252 replay passed ${1:-including Lean}"
