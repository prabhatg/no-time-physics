#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c *.sha256
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
if [[ " $* " != *" --skip-lean "* ]];then
  bash proof.sh Anomaly | diff -u Anomaly.log -
  echo 'Lean recompiled'
fi
if grep -E 'warning|sorryAx|error:' Anomaly.log;then exit 1;fi
test "$(grep -c 'axioms' Anomaly.log)" = 29
python gates.py|diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 25
test "$(grep -c ' sat$' gates.log)" = 15
test "$(ls smt/*.smt2|wc -l)" = 40
for f in smt/*.smt2;do
  grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log
done
echo 'Z3 25 UNSAT, 15 SAT'
g++ -O3 -std=c++17 -shared -fPIC sweep.cpp color.cpp -o "$t/lib.so"
for mod in sweep point lab noise color transport analytic controls;do
  if [[ "$mod" = color ]];then
    python color.py "$t/lib.so" > "$t/color.raw"
    gzip -dc color-raw.gz > "$t/ref"
    python compare.py "$t/ref" "$t/color.raw"
    grep -v '^sample ' "$t/color.raw" > "$t/color.log"
  else
    python "$mod.py" "$t/lib.so" > "$t/$mod.log"
  fi
  python compare.py "$mod.log" "$t/$mod.log"
  echo "$mod passed"
done
python figure.py | diff -u screen.svg -
echo 'LAW-0314 verification passed'
