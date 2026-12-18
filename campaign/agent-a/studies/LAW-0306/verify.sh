#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256 forecast.sha256 attacks.sha256 transfer.sha256 review-plan.sha256 repair.sha256 boundary.sha256
python gates.py | diff -u gates.log -
python witnesses.py | diff -u witnesses.log -
python boundary.py | diff -u boundary.log -
test "$(cat gates.log boundary.log|grep -c ' unsat$')" = 25
test "$(cat gates.log boundary.log|grep -c ' sat$')" = 9
for s in smt/*.smt2; do
    grep -Fxq "$(basename "$s" .smt2) $(z3 "$s")" gates.log boundary.log
done
echo 'Z3 25 UNSAT, 9 SAT'
for part in Flux Record; do
    if [[ ${1:-} != --skip-lean ]]; then
        bash proof.sh "$part" | diff -u "$part.log" -
        echo "$part recompiled"
    fi
    if grep -E 'sorryAx|warning|error:' "$part.log"; then exit 1; fi
done
test "$(cat Flux.log Record.log|grep -c 'axioms')" = 36
for s in transport lab tomography geometry histories repair scales mirror; do
    python "$s.py" | diff -u "$s.log" -
    echo "$s passed"
done
python figure.py | diff -u loop.svg -
echo 'LAW-0306 verification passed'
