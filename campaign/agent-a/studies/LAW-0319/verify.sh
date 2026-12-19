#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c *.sha256
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
for p in Transfer Inverse Mesh;do
  if [[ " $* " != *" --skip-lean "* ]];then
    bash proof.sh "$p" >"$t/$p.log"
    diff -u "$p.log" "$t/$p.log"
    echo "$p Lean recompiled"
  fi
  if grep -E 'warning|sorryAx|error:' "$p.log";then exit 1;fi
done
test "$(cat Transfer.log Inverse.log Mesh.log|grep -c 'axioms')" = 27
python gates.py|diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 29
test "$(grep -c ' sat$' gates.log)" = 15
test "$(ls smt/*.smt2|wc -l)" = 44
for f in smt/*.smt2;do
  grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log
done
echo 'Z3 29 UNSAT, 15 SAT'
for mod in recover refine fit smooth contrast active calibration evolve ruler change;do
  python "$mod.py" > "$t/$mod.log"
  python compare.py "$mod.log" "$t/$mod.log"
  echo "$mod passed"
done
python figure.py | diff -u screen.svg -
echo 'LAW-0319 verification passed'
