#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256 forecast.sha256 review-plan.sha256 extra.sha256 transfer.sha256 order-plan.sha256 inputs.sha256
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
python gates.py | diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 17
test "$(grep -c ' sat$' gates.log)" = 9
for s in smt/*.smt2; do
    grep -Fxq "$(basename "$s" .smt2) $(z3 "$s")" gates.log
done
echo 'Z3 17 UNSAT, 9 SAT'
if [[ ${1:-} != --skip-lean ]]; then
    bash proof.sh | diff -u Copies.log -
    echo 'Lean recompiled'
fi
test "$(grep -c 'axioms' Copies.log)" = 30
if grep -E 'sorryAx|warning|error:' Copies.log; then exit 1; fi
g++ -O3 -shared -fPIC links.cpp -o "$temp/links.so"
python labs.py small | diff -u small.log -
echo '4,882 chain-pair cases matched'
python labs.py "$temp/links.so" | diff -u diamond.log -
python labs.py "$temp/links.so" --occupancy | diff -u occupancy.log -
echo '48 paired diamonds, both mask choices matched'
for s in families pulse optical; do
    python "$s.py" | diff -u "$s.log" -
    echo "$s passed"
done
python figure.py | diff -u receivers.svg -
for s in signed effective;do python "$s.py" |diff -u "$s.log" -;done
python region.py "$temp/links.so" |diff -u region.log -
python detectors.py |diff -u detectors.log -
echo "Agent B 647 extension passed"
echo 'LAW-0305 verification passed'
