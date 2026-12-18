#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256 forecast.sha256 extension.sha256 attack.sha256 review-plan.sha256 tails.sha256
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
if [[ ${1:-} != --skip-lean ]]; then
    bash proof.sh Overlap |diff -u Overlap.log -
    echo "Lean recompiled"
fi
test "$(grep -c 'axioms' Overlap.log)" = 17
if grep -E 'warning|sorryAx|error:' Overlap.log;then exit 1;fi
python gates.py |diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 18
test "$(grep -c ' sat$' gates.log)" = 5
for f in smt/*.smt2; do
    grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log
done
echo 'Z3 18 UNSAT, 5 SAT'
cp orders.py stems.py "$t/"
(cd "$t" && python stems.py) |diff -u search2.log -
for n in 2 3 4;do cmp "solution$n.json" "$t/solution$n.json";done
echo 'Search reproduced'
for mod in certificate assay challenge interval overlap epochs flow;do
    python "$mod.py"|diff -u "$mod.log" -
    echo "$mod passed"
done
python figure.py |diff -u readout.svg -
echo 'LAW-0308 verification passed'
