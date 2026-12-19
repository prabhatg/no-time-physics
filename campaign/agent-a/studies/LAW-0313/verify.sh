#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c *.sha256
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
if [[ " $* " != *" --skip-lean "* ]];then
  bash proof.sh Flux | diff -u Flux.log -
  echo 'Lean recompiled'
fi
if grep -E 'warning|sorryAx|error:' Flux.log;then exit 1;fi
test "$(grep -c 'axioms' Flux.log)" = 19
python gates.py|diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 34
test "$(grep -c ' sat$' gates.log)" = 10
test "$(ls smt/*.smt2|wc -l)" = 44
for f in smt/*.smt2;do
  grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log
done
echo 'Z3 34 UNSAT, 10 SAT'
for mod in gram haar spectrum center boost vortex dense geometry vector;do
  python "$mod.py" > "$t/$mod.log"
  python compare.py "$mod.log" "$t/$mod.log"
  echo "$mod passed"
done
python figure.py | diff -u screen.svg -
echo 'LAW-0313 verification passed'
