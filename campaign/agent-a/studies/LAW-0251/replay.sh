#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 design.sha256 post.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py mixed.cpp phase.cpp tail.cpp "$d/"
cp -R tilt "$d/"
(
 cd "$d"
 python generate.py
 for name in mixed visible;do g++ -std=c++17 -O3 -ffp-contract=off -Wall "$name.cpp" -o "$name";done
 for name in phase tail;do g++ -std=c++17 -O3 -ffp-contract=off -shared -fPIC "$name.cpp" -o "$name.so";done
)
diff -q visible.cpp "$d/visible.cpp"
(cd "$d"; python grid.py ./mixed >grid.log; python crossing.py ./mixed >crossing.log) &
grid=$!
(cd "$d"; python edge.py ./mixed >edge.log; python counter.py ./mixed >counter.log) &
edge=$!
(cd "$d/tilt";export PYTHONPATH=.; python ../visible.py ../visible >../visible.log; python ../tail.py "$d/tail.so" >../tail.log) &
vis=$!
(cd "$d/tilt";PYTHONPATH=. python ../phase.py "$d/phase.so" >../phase.log;cd ..; python check.py >check.log; python figure.py > figure.svg) &
wave=$!
if [[ "${1:-}" == --skip-lean ]];then
 echo 'Partial replay, Lean compilation skipped.'
else
 : "${MATHLIB_ROOT:?built Mathlib 4.19.0 required}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean --version
 lean -j2 Mixed.lean |diff -u Mixed.log -
fi
test "$(grep -c axioms Mixed.log)" -eq 17
if grep -E 'warning:|error:|sorryAx' Mixed.log;then exit 1;fi
test "$(grep -c ' unsat$' check.log)" -eq 8
test "$(grep -c ' sat$' check.log)" -eq 5
for name in capacity kinetic probe tilt;do bash "$name/replay.sh" "$@";done
for id in "$grid" "$edge" "$vis" "$wave";do wait "$id";done
for file in grid.log samples.csv last.csv edge.log counter.log crossing.log visible.log tail.log phase.log check.log figure.svg;do diff -q "$file" "$d/$file";done
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0251 replay passed ${1:-including Lean}"
