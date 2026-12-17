#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 LC_ALL=C
sha256sum --quiet -c freeze.sha256 extension.sha256 conserved.sha256
for f in rivals cone contrast conserved; do
    python "$f.py" | diff -u "$f.log" -
done
if [[ ${1:-} != --skip-lean ]]; then
    bash test.sh | diff -u Density.log -
fi
test "$(grep -c axioms Density.log)" -eq 17
test "$(grep -c ' sat$' rivals.log)" -eq 7
test "$(grep -c ' unsat$' rivals.log)" -eq 7
if grep -E 'warning:|error:|sorryAx' *.log;then exit 1;fi
echo 'Density and light-cone tests passed'
