#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 slope.sha256 window.sha256 review-plan.sha256 controls.sha256
if [[ "${1:-}" == "--skip-lean" ]]; then
  echo 'PARTIAL replay. Lean recompilation skipped at request.'
  (cd cones && sha256sum --quiet -c freeze.sha256 extension.sha256 && python cone.py | diff -u cone.log -)
else
  : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
  lean --version
  for i in Mix Bound Coherence; do lean "$i.lean" | diff -u "$i.log" -; done
  bash cones/replay.sh
fi
test "$(grep -h 'depends on axioms' Mix.log Bound.log Coherence.log cones/Cones.log|wc -l)" -eq 27
if grep -E 'sorryAx|error:' Mix.log Bound.log Coherence.log cones/Cones.log; then exit 1; fi
for i in law control slope coherence switch; do python "$i.py" |diff -u "$i.log" -; echo "Verified $i"; done
python figure.py |diff -u figure.svg -
for i in inverse ranging recoil width noise;do bash "$i/replay.sh";done
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0229 replay passed ${1:-including Lean}"
