#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256 forecast.sha256 probes.sha256 extension.sha256 review-plan.sha256 crossover.sha256 memory-plan.sha256 heavy.sha256
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
if [[ " $* " != *" --skip-lean "* ]];then
  bash proof.sh Readout | diff -u Readout.log -
  echo 'Lean recompiled'
fi
if grep -E 'warning|sorryAx|error:' Readout.log;then exit 1;fi
test "$(grep -c 'axioms' Readout.log)" = 34
python gates.py|diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 29
test "$(grep -c ' sat$' gates.log)" = 9
test "$(ls smt/*.smt2|wc -l)" = 38
for f in smt/*.smt2;do
  grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log
done
echo 'Z3 29 UNSAT, 9 SAT'
if [[ " $* " == *" --reuse-heavy "* ]];then
  sha256sum heavy.sha256 | diff - <(head -1 heavy-result.log)
  echo 'Large numerical suite replayed separately in clean extraction, manifest matched'
  cat heavy-result.log
else
  bash heavy.sh
fi
for mod in signed shell gaussian screen memory fits;do
  python "$mod.py" > "$t/$mod.log"
  python compare.py "$mod.log" "$t/$mod.log"
  echo "$mod passed"
done
python figure.py|diff -u scale.svg -
echo 'LAW-0311 verification passed'
