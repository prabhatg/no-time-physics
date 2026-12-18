#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256 inputs.sha256 forecast.sha256 extension.sha256
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
for f in band signed curved horizon records mirror gates;do
  python "$f.py" | diff -u "$f.log" -
  echo "$f passed"
done
python moment.py | tail -44 | diff -u moment.log -
for s in smt/*.smt2;do
  grep -Fxq "$(basename "$s" .smt2) $(z3 "$s")" gates.log
done
if [[ ${1:-} != --skip-lean ]]; then
  bash proof.sh Transfer | diff -u Transfer.log -
  echo 'Lean recompiled'
fi
test "$(grep -c 'depends on axioms' Transfer.log)" = 18
if grep -Eq 'sorryAx|warning|error:' Transfer.log; then exit 1; fi
g++ -O3 -shared -fPIC links.cpp -o "$t/links.so"
python sj.py "$t/links.so" > "$t/out"
python compare.py sj.log "$t/out"
python summarize.py | diff -u summary.log -
python figure.py | diff -u entropy.svg -
echo "90 finite state tests and 810 subregion rows replayed"
