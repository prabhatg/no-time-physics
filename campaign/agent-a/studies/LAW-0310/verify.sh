#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256 forecast.sha256 attacks.sha256 review-plan.sha256
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
if [[ ${1:-} != --skip-lean ]]; then
    bash proof.sh Gauge |diff -u Gauge.log -
    echo "Lean recompiled"
fi
if grep -E 'warning|sorryAx|error:' Gauge.log;then exit 1;fi
test "$(grep -c 'axioms' Gauge.log)" = 22
python gates.py|diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 17
test "$(grep -c ' sat$' gates.log)" = 8
test "$(ls smt/*.smt2|wc -l)" = 25
for f in smt/*.smt2;do
  grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log
done
echo 'Z3 17 UNSAT, 8 SAT'
for mod in controls loops chains color plaquette;do
    python "$mod.py" > "$t/$mod.log"
    python compare.py "$mod.log" "$t/$mod.log"
    echo "$mod passed"
done
python figure.py |diff -u diamonds.svg -
echo 'LAW-0310 verification passed'
