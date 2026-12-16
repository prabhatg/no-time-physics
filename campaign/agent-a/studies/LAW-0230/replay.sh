#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 energy.sha256 port.sha256 joined.sha256 review-plan.sha256
if [[ "${1:-}" == "--skip-lean" ]]; then
  echo 'PARTIAL replay. Lean recompilation skipped at request.'
  (cd transport && sha256sum --quiet -c freeze.sha256 followup.sha256 count-plan.sha256 && python evolve.py | diff -u evolve.log -)
else
  : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
  lean --version
  for i in Tree Soft; do lean "$i.lean" | diff -u "$i.log" -; done
  bash transport/replay.sh
fi
test "$(grep -h 'depends on axioms' Tree.log Soft.log transport/Evolve.log|wc -l)" -eq 27
if grep -E 'sorryAx|error:' Tree.log Soft.log transport/Evolve.log; then exit 1; fi
for i in fit metric field checks energy joined; do python "$i.py" |diff -u "$i.log" -; echo "Verified $i"; done
python figure.py |diff -u figure.svg -
for i in boost infrared readout shape tags;do bash "$i/replay.sh";done
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0230 replay passed ${1:-including Lean}"
