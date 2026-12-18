#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256 forecast.sha256 extension.sha256 depth.sha256 flat.sha256 review-plan.sha256 aliases.sha256 fermion-plan.sha256 smear-plan.sha256 projection-plan.sha256 singular-plan.sha256
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
for mod in Ports Fermion;do
  if [[ ${1:-} != --skip-lean ]]; then
    bash proof.sh "$mod"|diff -u "$mod.log" -
    echo "$mod recompiled"
  fi
  if grep -E 'warning|sorryAx|error:' "$mod.log";then exit 1;fi
done
test "$(cat Ports.log Fermion.log|grep -c 'axioms')" = 34
python gates.py|diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 20
test "$(grep -c ' sat$' gates.log)" = 6
for f in smt/*.smt2;do
  grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log
done
echo 'Z3 20 UNSAT, 6 SAT'
g++ -std=c++17 -O3 -fPIC -shared links.cpp -o "$t/link.so"
for mod in response threshold shell diamond growth bell optics poles sprinkle projection singular;do
    python "$mod.py" "$t/link.so" > "$t/$mod.log"
    python compare.py "$mod.log" "$t/$mod.log"
    echo "$mod passed"
done
python figure.py |diff -u scale.svg -
echo 'LAW-0309 verification passed'
